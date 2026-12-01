"""Structure and plumbing: ids, labels, save and reopen, phone width, print, the file-drop overlay, keyboard tabs."""
import collections, json, re, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from common import PAGE, URL, TABS, ALL, check, done, browser, page

s = PAGE.read_text(encoding="utf-8")
h = s[:s.index("<script>")]; sc = s[s.index("<script>"):]
ids = re.findall(r'\sid="([^"]+)"', h)
dups = [k for k, v in collections.Counter(ids).items() if v > 1]
check(not dups, f"duplicate ids: {dups}")
refs = set(re.findall(r"\$\('([A-Za-z0-9_-]+)'\)", sc))
missing = sorted(r for r in refs if r not in set(ids) and not r.startswith(("panel-", "tab-")))
check(not missing, f"ids used in the script but missing from the page: {missing}")

def results(P):
    out = {}
    for t in TABS:
        P.click("#tab-" + t)
        out[t] = P.evaluate("(t) => (document.querySelector('#panel-' + t + ' .results') || document.getElementById('panel-' + t)).innerText.replace(/\\s+/g, ' ')", t)
    return out

with sync_playwright() as p:
    b = browser(p)
    ctx = b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto(URL); pg.evaluate("window.__plainFiles = true")
    unl = pg.evaluate("[...document.querySelectorAll('input:not([type=radio]):not([type=checkbox]):not([type=hidden]), select, textarea')].filter(e => !e.getAttribute('aria-label') && !(e.id && document.querySelector('label[for=\"' + e.id + '\"]'))).map(e => e.id)")
    check(not unl, f"inputs without a label: {unl}")
    # save a changed setup and open it on a fresh page: every tab must match
    pg.select_option("#material", "aus"); pg.click("#tab-em"); pg.select_option("#emOp", "slot")
    live = results(pg); pg.click("#tab-em")
    with pg.expect_download() as dl:
        pg.click("#saveBtn")
    fp = Path(tempfile.gettempdir()) / "rennscot-setup-test.json"; dl.value.save_as(fp)
    st = json.loads(fp.read_text())
    check(not [k for k in st["f"] if k.startswith("hm")], "setup files must not carry Tool importer fields")
    p2 = ctx.new_page(); p2.goto(URL); p2.set_input_files("#openFile", str(fp)); p2.wait_for_timeout(300)
    fresh = results(p2)
    check(all(live[t] == fresh[t] for t in TABS), f"tabs that differ after save and open: {[t for t in TABS if live[t] != fresh[t]]}")
    # phone width
    ph = ctx.new_page(); ph.set_viewport_size({"width": 360, "height": 780}); ph.goto(URL)
    for t in ALL:
        ph.select_option("#tabPick", t)
        w = ph.evaluate("document.documentElement.scrollWidth")
        check(w <= 361, f"phone overflow on {t}: {w}px")
    # print hides the controls
    pg.click("#tab-em"); pg.emulate_media(media="print")
    check(not pg.is_visible(".tabs") and not pg.is_visible("#tab-hm"), "print should hide the tab bar and header buttons")
    pg.emulate_media(media="screen")
    # keyboard: arrows move along the tab bar and skip the Tool importer
    pg.focus("#tab-tp"); pg.keyboard.press("ArrowRight")
    check(pg.evaluate("document.activeElement.id") == "tab-fs", "ArrowRight from the last tab should wrap to the first")
    # the Tool importer opens from the header and the setup-file drop stays out of its way
    pg.click("#tab-hm")
    check(pg.get_attribute("#tab-hm", "aria-pressed") == "true" and pg.is_visible("#panel-hm"), "Tool importer button should open its page")
    dt = pg.evaluate_handle("() => { const d = new DataTransfer(); d.items.add(new File(['x'], 'chart.png', { type: 'image/png' })); return d; }")
    pg.dispatch_event("body", "dragenter", {"dataTransfer": dt})
    check(not pg.is_visible("#dropHint"), "the setup-file overlay shouldn't show on the Tool importer")
    check(not errs, f"script errors: {errs}")
    b.close()
done("audit")
