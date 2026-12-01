"""Results on every tab must match the version on main, except the tabs a change is meant to touch.

Usage: python tests/test_compare.py [--allow em,hm] [--baseline path/to/old.html]
Without --baseline it uses index.html from origin/main (or main)."""
import argparse, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
from common import PAGE, ROOT, TABS, EM_OPS, check, done, browser, page

ap = argparse.ArgumentParser(); ap.add_argument("--allow", default=""); ap.add_argument("--baseline", default="")
a = ap.parse_args(); allow = set(x for x in a.allow.split(",") if x)
if a.baseline:
    base = Path(a.baseline).resolve()
else:
    old = None
    for ref in ["origin/main", "main"]:
        r = subprocess.run(["git", "show", f"{ref}:index.html"], cwd=ROOT, capture_output=True)
        if r.returncode == 0:
            old = r.stdout; break
    if old is None:
        print("compare: no baseline on main (first commit?); skipped"); sys.exit(0)
    base = Path(tempfile.gettempdir()) / "rennscot-baseline.html"; base.write_bytes(old)
if base.read_bytes() == PAGE.read_bytes():
    print("compare: index.html is the same as the baseline; skipped"); sys.exit(0)

def snap(pg):
    out = {}
    for mat in ["mild", "alloy", "aus", "alw", "ti", "h45"]:
        pg.select_option("#material", mat)
        for t in TABS:
            pg.click("#tab-" + t)
            ops = EM_OPS if t == "em" else [None]
            for op in ops:
                if op: pg.select_option("#emOp", op)
                out[(mat, t, op)] = pg.evaluate("(t) => (document.querySelector('#panel-' + t + ' .results') || document.getElementById('panel-' + t)).innerText.replace(/\\s+/g, ' ')", t)
            if t == "em": pg.select_option("#emOp", "rough")
    return out

with sync_playwright() as p:
    b = browser(p)
    A = page(b); A.goto(base.as_uri()); old = snap(A)
    B = page(b); B.goto(PAGE.as_uri()); new = snap(B)
    changed = sorted({k[1] for k in old if old[k] != new.get(k)})
    print("  tabs with changed results:", changed or "none", "| allowed:", sorted(allow) or "none")
    for tab in changed:
        if tab not in allow:
            k = next(k for k in old if k[1] == tab and old[k] != new[k])
            x, y = old[k], new[k]; i = next((i for i in range(min(len(x), len(y))) if x[i] != y[i]), 0)
            check(False, f"{k}: results changed but the tab isn't in --allow\n      was: …{x[max(0, i - 50):i + 80]}\n      now: …{y[max(0, i - 50):i + 80]}")
    b.close()
done("compare with main")
