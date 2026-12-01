"""Every tab and mode, with every material in both unit systems: no NaN/undefined/Infinity on screen and no script errors."""
from playwright.sync_api import sync_playwright
from common import URL, ALL, EM_OPS, BAD, check, done, browser, page, panel_text

MODES = {
    "fs": [("radio", "ins", v) for v in ["shoulder", "face45", "round", "highfeed"]],
    "em": [("select", "emOp", v) for v in EM_OPS],
    "sf": [("radio", "sfMode", "ball"), ("radio", "sfMode", "face")],
    "tap": [("radio", "tapKind", v) for v in ["std", "heli", "plain", "dowel"]],
}
with sync_playwright() as p:
    b = browser(p); pg = page(b); pg.goto(URL)
    mats = pg.eval_on_selector_all("#material option", "els => els.map(e => e.value)")
    n = 0
    for units in ["in", "mm"]:
        pg.check(f'input[name="units"][value="{units}"]')
        for tab in ALL:
            pg.click("#tab-" + tab)
            for m in mats:
                pg.select_option("#material", m)
                for mode in MODES.get(tab, [None]):
                    if mode:
                        if mode[0] == "select":
                            pg.select_option("#" + mode[1], mode[2])
                        else:
                            el = pg.query_selector(f'input[name="{mode[1]}"][value="{mode[2]}"]')
                            if not el or not el.is_visible():
                                continue
                            el.click()
                    txt = panel_text(pg, tab); n += 1
                    if BAD.search(txt):
                        line = [l for l in txt.split("\n") if BAD.search(l)][0][:100]
                        check(False, f"{units} {tab} {m or 'other'} {mode}: {line}")
    check(not pg.errors, f"script errors: {pg.errors[:5]}")
    print(f"  {n} states checked")
    b.close()
done("sweep")
