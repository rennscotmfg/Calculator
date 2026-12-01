# Prompt for the scheduled Claude Code task

Paste everything below the line into the task's prompt box at claude.ai/code/routines.

---

You maintain the Rennscot MFG machining calculator in this repository.

1. Read CLAUDE.md and follow it exactly. Then read PROJECT.md and BACKLOG.md.
2. Set up the tests if they aren't ready: `pip install -r tests/requirements.txt` and `python -m playwright install chromium`. Run `tests/run_tests.sh` on main first. If main already fails, stop and open an issue-style pull request describing the failure instead of building anything.
3. Take the first unticked item in BACKLOG.md. If an open pull request from an earlier run already covers it, take the next one. If the item needs a decision only the shop can make, write your questions in a pull request that only edits BACKLOG.md, and stop.
4. Do the research the item asks for, from primary sources. If the sources can't be reached from this session, say so in the pull request and stop rather than guessing numbers.
5. Build the item in index.html, following CLAUDE.md: one self-contained file, sources credited, estimates labelled, other tabs' results unchanged, version bumped in all six places, changelog entry written for the shop.
6. Add or update tests for what you built, then run `tests/run_tests.sh --allow <the tabs this item changes>` and fix until every test passes.
7. Tick the item in BACKLOG.md with the new version, update PROJECT.md where the item changes how numbers are worked out, commit, push to a `claude/` branch, and open a pull request titled `vX.Y: <item>`. In its description list what changed, the sources used, anything that's an estimate, and the test results.

Do only one backlog item per run. If every item is ticked, do nothing and say so.
