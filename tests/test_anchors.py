"""Published worked examples and reference values the calculator must keep reproducing.
If a backlog item changes one of these on purpose, update the value here and say why in the pull request."""
from playwright.sync_api import sync_playwright
from common import URL, check, done, browser, page, setval

def card(pg, t):
    return pg.evaluate("(t) => document.querySelector('#panel-' + t + ' .card').innerText.replace(/\\n+/g, ' | ')", t)

with sync_playwright() as p:
    b = browser(p); pg = page(b); pg.goto(URL); t = lambda s: pg.inner_text(s)

    # Harvey Tool's thread milling example: 9/16-12 internal in 17-4, 0.375 cutter, 150 SFM -> S1528, edge 3.12, center 1.04 in/min
    pg.select_option("#material", "ph"); pg.click("#tab-tm"); pg.select_option("#tmThread", "0:12")
    setval(pg, "tmDc", "0.375"); setval(pg, "tmVc", "150")
    c = card(pg, "tm")
    check("S1528" in c and "F1.04" in c and "3.12 in/min" in c, "Harvey thread milling example (S1528, F1.04, edge 3.12): " + c[:160])

    # Sandvik's thread turning infeed example: 1.5 mm pitch, 0.94 mm deep, 6 passes -> 0.23, 0.19, 0.17, 0.14, 0.11, 0.10 mm
    pg.select_option("#material", "alloy"); pg.check('input[name="units"][value="mm"]'); pg.click("#tab-tt")
    pg.check("input[name=ttSys][value=mm]"); pg.select_option("#ttThread", "2:8")
    setval(pg, "ttDepth", "0.94"); setval(pg, "ttPasses", "6"); pg.check("input[name=ttInfeed][value=radial]")
    c = card(pg, "tt")
    for i, v in enumerate(["0.230", "0.190", "0.174", "0.134", "0.113", "0.099"]):
        check(f"Pass {i + 1} | {v}" in c, f"Sandvik thread turning pass {i + 1} should be {v} mm")
    pg.check('input[name="units"][value="in"]')

    # True position default: hole 0.003/0.004 off, MMC 0.498-0.506, measured 0.502 -> TP 0.0100, bonus 0.0040, allowed 0.0140, 71% used
    pg.click("#tab-tp"); c = card(pg, "tp")
    check("Ø0.0100" in c and "0.0040 in" in c and "0.0140 in" in c and "71 %" in c and "PASS" in c, "true position default example: " + c[:200])

    # End mill reference values, 1/2 in 4-flute in alloy steel, default inputs
    pg.select_option("#material", "alloy"); pg.click("#tab-em")
    pg.select_option("#emOp", "rough")
    check((t("#emS"), t("#emF")) == ("955", "13.2"), f"roughing S955 F13.2, got S{t('#emS')} F{t('#emF')}")
    pg.select_option("#emOp", "slot")
    check((t("#emS"), t("#emF")) == ("2674", "18.2"), f"slotting S2674 F18.2 (350 SFM, 0.0017 in slot data), got S{t('#emS')} F{t('#emF')}")
    pg.select_option("#emOp", "helix")
    hx = [l for l in t("#emExtra").split("\n") if l.startswith("Helix")]
    check((t("#emS"), t("#emF")) == ("2521", "10.6") and hx and "about 1.6 min" in hx[0], f"helical bore Ø1.000 x 0.750: S2521 F10.6, 1.6 min; got S{t('#emS')} F{t('#emF')} {hx}")

    check(not pg.errors, f"script errors: {pg.errors}")
    b.close()
done("anchors")
