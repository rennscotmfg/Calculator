"""The page's script parses (Node's checker), and the page loads with no script errors."""
import shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright
from common import PAGE, URL, check, done, browser, page

s = PAGE.read_text(encoding="utf-8")
js = s[s.index("<script>") + 8: s.rindex("</script>")]
if shutil.which("node"):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
    r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
    check(r.returncode == 0, "script syntax: " + r.stderr.strip()[:300])
else:
    print("  (node not found; skipping the syntax check)")
with sync_playwright() as p:
    b = browser(p); pg = page(b); pg.goto(URL)
    check(not pg.errors, f"errors on load: {pg.errors}")
    ver = pg.inner_text("#verBadge")
    check(ver.startswith("v"), "version badge missing")
    check(f"content=\"{ver[1:]}\"" in s, f"<meta name=version> doesn't match the badge {ver}")
    check(f"APP_VERSION = '{ver[1:]}'" in s, f"APP_VERSION doesn't match the badge {ver}")
    check(f"What’s new in version {ver[1:]} " in s, "the changelog summary doesn't name the current version")
    b.close()
done("syntax and load")
