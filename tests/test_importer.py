"""Tool importer (hyperMILL): page reading, calculator fill against the End mill tab, XML, downloads, kept tools,
library loading, and the Claude features against a stand-in for the Claude viewer."""
import base64, io, math, re, tempfile, zipfile
import xml.dom.minidom as MD
from pathlib import Path
from playwright.sync_api import sync_playwright
from common import URL, check, done, browser, page

PAGE_TEXT = (Path(__file__).parent / "page81931.txt").read_text(encoding="utf-8")
SQUARE = """Helical Solutions
4 Flute - Square - Reduced Neck
Tool # 59575
Cutter Diameter: 0.3750"
Shank Diameter: 0.3750"
Length of Cut: 0.5625"
Length Below Shank: 1.5000"
Neck Diameter: 0.3500"
Overall Length: 3.0000"
Number of Flutes: 4
Profile: Square
Coating: AlTiN Nano"""
STUB = """
window.__saved = [];
const ans = { brand: 'Helical', edp: '81931', series: '6 Flute - Ball', profile: 'Ball', d: '1/2"', ds: 0.5, loc: '0.6250 in', oal: 2.5, reach: null, neck: null, cr: null, z: '6', coating: 'Tplus', units: 'in' };
const chartRows = { rows: [ { material: 'Steels 4140', hardness: '<35 HRC', operation: 'Finishing', sfm: 390, ipt: 0.0021, adoc: 1.5, adoc_unit: 'xD', rdoc: 0.02, rdoc_unit: 'xD', ipt_note: 'exact' } ], notes: [] };
const fn = async (prompt, opts) => ({ text: '```json\\n' + JSON.stringify(/Speeds & Feeds chart/.test(prompt) ? chartRows : ans) + '\\n```' });
if (!/old/.test(location.search)) fn.json = async (prompt) => /Speeds & Feeds chart/.test(prompt) ? chartRows : ans;
fn.limits = async () => ({ images: { mediaTypes: ['image/png'] } });
const downloads = { save: async (req) => { const buf = await req.data.arrayBuffer(); window.__saved.push({ name: req.filename, b64: btoa(String.fromCharCode(...new Uint8Array(buf))) }); return { status: 'saved' }; } };
window.claude = { use: (n) => new Promise((res) => setTimeout(() => res(n === 'sample' ? fn : n === 'downloads' ? downloads : null), 20)) };
"""

def cell(pg, mi, pi, k):
    return pg.evaluate("([mi, pi, k]) => { const e = document.getElementById('hmg-' + mi + '-' + pi + '-' + k); return e.value !== undefined ? e.value : e.textContent; }", [mi, pi, k])

with sync_playwright() as p:
    b = browser(p)
    ctx = b.new_context(viewport={"width": 1400, "height": 1000}, accept_downloads=True)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto(URL); pg.evaluate("localStorage.clear()"); pg.reload(); pg.click("#tab-hm")
    v = lambda k: pg.input_value("#hm-" + k)

    # 1. Reading a copied Helical page
    pg.fill("#hmSrcText", PAGE_TEXT); pg.click("#hmParse")
    got = {k: v(k) for k in ["edp", "brand", "d", "z", "loc", "oal", "ds", "coating", "series"]}
    want = {"edp": "81931", "brand": "Helical", "d": "0.5", "z": "6", "loc": "0.625", "oal": "2.5", "ds": "0.5", "coating": "TPLUS", "series": "6 Flute - Ball - Variable Pitch (Tplus)"}
    check(got == want, f"reading the 81931 page: {got}")
    check(pg.eval_on_selector("input[name=hmType]:checked", "e => e.value") == "ball", "81931 should read as a ball nose")

    # 2. The calculator fill equals the End mill tab for the same tool and cut
    pg.fill("#hmSrcText", SQUARE); pg.click("#hmParse")
    pg.check('input[name="hmType"][value="square"]')
    for k, val in [("d", "0.5"), ("z", "4"), ("loc", "1"), ("oal", "3"), ("ds", "0.5"), ("reach", ""), ("neck", "")]:
        pg.fill("#hm-" + k, val)
    pg.click("#hmCalc")
    mats = pg.eval_on_selector_all("#hmMapTbl tbody tr", "els => els.map(e => [e.cells[0].textContent, e.querySelector('select').value])")
    purps = pg.eval_on_selector_all("#hmOpTbl tbody tr", "els => els.map(e => [e.cells[0].textContent, e.querySelector('select').value])")
    eng = {"rough": (20, 1.0), "semi": (5, 0.75), "wall": (2, 0.5)}
    rows = []
    for mi, (mname, uid) in enumerate(mats):
        for pi, (pname, op) in enumerate(purps):
            if uid and op in eng:
                rows.append((mi, pi, uid, op, cell(pg, mi, pi, "sfm"), cell(pg, mi, pi, "ipt"), cell(pg, mi, pi, "rpm").replace(",", "")))
    check(len(rows) >= 10, f"calculator fill should cover the library: {len(rows)} rows")
    pg.click("#tab-em")
    for mi, pi, uid, op, sfm, ipt, rpm in rows:
        pg.select_option("#material", uid); pg.select_option("#emOp", op)
        for k, val in [("emD", "0.5"), ("emZ", "4"), ("emLoc", "1"), ("emStick", "1.125"), ("emHelix", ""), ("emCr", "")]:
            pg.fill("#" + k, val)
        pg.fill("#emAe", str(eng[op][0])); pg.fill("#emAp", str(eng[op][1]))
        s_em, fz_em = float(pg.inner_text("#emS")), float(pg.inner_text("#emFz").split()[0])
        check(abs(float(rpm) - s_em) <= max(2, s_em * 0.003), f"{uid} {op}: importer {rpm} rpm vs End mill {s_em}")
        check(abs(float(ipt) - fz_em) <= fz_em * 0.02, f"{uid} {op}: importer IPT {ipt} vs End mill {fz_em}")
    pg.click("#tab-hm")

    # 3. XML: valid, hyperMILL's own formulas reproduce the rpm and feed, plunge angles set
    pg.wait_for_timeout(300)
    xml = pg.evaluate("document.getElementById('hmXml').textContent")
    dom = MD.parseString(xml.encode("utf-8"))
    tecs = [t for t in dom.getElementsByTagName("tecset") if any(q.getAttribute("name") == "material" for q in t.getElementsByTagName("param"))]
    check(dom.documentElement.tagName == "omtdx" and len(tecs) >= 10, f"XML: {dom.documentElement.tagName}, {len(tecs)} material tecsets")
    for ts in tecs[:6]:
        P = {q.getAttribute("name"): q.getAttribute("value") for q in ts.getElementsByTagName("param")}
        n = float(P["cuttingSpeed"]) * 12 / (math.pi * 0.5); f = float(P["feedratePerEdge"]) * 4 * n
        check(abs(float(P["spindleSpeed"]) - n) < 1.5 and abs(float(P["planeFeedrate"]) - f) < 0.05, f"tecset rpm/feed formulas: {P['spindleSpeed']} vs {n:.1f}, {P['planeFeedrate']} vs {f:.2f}")
    check(len(set(re.findall(r'plungeAngle" value="([^"]+)"', xml))) >= 2, "plunge angles should follow the material")

    # 4. Local download saves the .xml; kept tools; library load and reset
    with pg.expect_download() as dl:
        pg.click("#hmDownload")
    check(dl.value.suggested_filename.endswith(".xml"), "a local copy should download a .xml")
    pg.click("#hmKeep"); pg.fill("#hmSrcText", PAGE_TEXT); pg.click("#hmParse"); pg.wait_for_timeout(300)
    xml2 = pg.evaluate("document.getElementById('hmXml').textContent")
    check(xml2.count("<tool type=") == 2, f"two kept tools in one file: {xml2.count('<tool type=')}")
    lib = Path(tempfile.gettempdir()) / "rennscot-lib.xml"
    lib.write_text(xml2.replace("Rennscot_Proshop_Library_ClaudeV3.db", "Other.db").replace("08406567-2188-4194-b37e-d57eb8734584", "11111111-2222-4333-8444-555555555555"), encoding="utf-8")
    pg.click("#hmLibBox summary"); pg.set_input_files("#hmLibFile", str(lib)); pg.wait_for_timeout(300)
    check("Other.db" in pg.inner_text("#hmLibChip"), "loading a library export should switch the library")
    pg.click("#hmLibReset")
    check("ClaudeV3" in pg.inner_text("#hmLibChip"), "reset should return to the B774 sample library")

    # 5. Claude features against a stand-in viewer, with and without sample.json
    for mode in ["", "?old"]:
        vp = ctx.new_page(); vp.on("pageerror", lambda e: errs.append("viewer " + str(e)[:200]))
        vp.add_init_script(STUB); vp.goto(URL + mode); vp.wait_for_timeout(200); vp.evaluate("localStorage.clear()"); vp.reload(); vp.wait_for_timeout(200); vp.click("#tab-hm")
        check(vp.is_visible("#hmParseAI") and vp.is_visible("#hmReader"), f"Claude buttons should show in the viewer {mode}")
        vp.fill("#hmSrcText", "some page text"); vp.click("#hmParseAI"); vp.wait_for_timeout(300)
        check(vp.input_value("#hm-d") == "0.5" and vp.input_value("#hm-loc") == "0.625" and vp.input_value("#hm-z") == "6", f"Ask Claude should fill sizes given as text {mode}: {vp.inner_text('#hmParseStatus')}")
        vp.evaluate("document.getElementById('hmChartTextBox').open = true"); vp.fill("#hmChartText", "chart text"); vp.click("#hmChart"); vp.wait_for_timeout(300); vp.click("#hmApply")
        check("1 rows put in the grid" in vp.inner_text("#hmChartStatus"), "chart rows should apply: " + vp.inner_text("#hmChartStatus"))
        vp.click("#hmDownload"); vp.wait_for_timeout(300)
        sv = vp.evaluate("window.__saved")
        ok = bool(sv) and sv[0]["name"].endswith(".zip") and zipfile.ZipFile(io.BytesIO(base64.b64decode(sv[0]["b64"]))).namelist()[0].endswith(".xml")
        check(ok, f"the viewer download should be a zip holding the xml {mode}")
        vp.close()
    check(not errs, f"script errors: {errs}")
    b.close()
done("tool importer")
