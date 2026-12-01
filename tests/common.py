"""Shared helpers for the calculator's browser tests (Playwright, headless Chromium)."""
import os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = Path(os.environ.get("CALC_FILE", ROOT / "index.html")).resolve()
URL = PAGE.as_uri()
BAD = re.compile(r"NaN|undefined|Infinity|\[object|(?<![A-Za-z])null(?![A-Za-z])")
TABS = ["fs", "em", "cmp", "ci", "rp", "sf", "tap", "ch", "bolt", "tm", "tr", "gr", "tt", "tp"]   # the tab bar
ALL = TABS + ["hm"]                                                                                    # plus the Tool importer
EM_OPS = ["rough", "slot", "hem", "semi", "wall", "floor", "thin", "helix"]

failures = []

def check(ok, what):
    """Record a failed check without stopping, so one run reports everything."""
    if not ok:
        failures.append(what)
        print("  FAIL:", what)
    return ok

def done(name):
    if failures:
        print(f"{name}: {len(failures)} failure(s)")
        sys.exit(1)
    print(f"{name}: all checks passed")

def browser(p):
    try:
        return p.chromium.launch()
    except Exception as e:
        print("Couldn't start Chromium. Run `python -m playwright install chromium` "
              "(in a cloud environment, allow the Playwright download domains; see README).")
        print(e)
        sys.exit(2)

def page(b, width=1280, height=1000, **kw):
    pg = b.new_page(viewport={"width": width, "height": height}, **kw)
    pg.errors = []
    pg.on("pageerror", lambda e: pg.errors.append(str(e)[:200]))
    pg.on("console", lambda m: pg.errors.append(m.text[:200]) if m.type == "error" else None)
    return pg

def setval(pg, el_id, value):
    pg.evaluate("([i, v]) => { const e = document.getElementById(i); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }", [el_id, str(value)])

def panel_text(pg, tab):
    return pg.evaluate("(t) => document.getElementById('panel-' + t).innerText", tab)
