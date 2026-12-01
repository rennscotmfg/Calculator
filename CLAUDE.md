# Instructions for Claude working in this repository

This repository is the Rennscot MFG machining calculator: one self-contained HTML file, `index.html`, used by machinists, CNC programmers and the shop owner at a job shop (mainly inch units, Haas VF-class mills and the shop's lathes). Read `PROJECT.md` for what every tab does, where each number comes from, and the history. `BACKLOG.md` is the list of work to do.

## Hard rules

- **One file, no dependencies.** Everything lives in `index.html`: HTML, CSS and JavaScript inline. No build step, no CDN scripts, no fonts or images from the web. Shop users download the file from SharePoint and open it offline in Chrome or Edge.
- **Two runtimes, both must work.** The same file also runs as a shared page in the Claude viewer, where `window.claude` exists. Code that saves files or calls Claude checks `IN_CLAUDE` / `window.claude` and falls back cleanly in a local file. Don't break either path.
- **Don't change results you weren't asked to change.** `tests/test_compare.py` fails when any tab's results differ from `main`, except the tabs you name with `--allow`. Only allow the tabs your backlog item is about.
- **Every number has a source.** Speeds, feeds, limits and formulas come from tool makers' published data first (Sandvik, Kennametal, Helical/Harvey, OSG, Mitsubishi, Seco, Walter, Iscar, YG-1, Guhring, Emuge…), then standards and handbooks. Credit them in that tab's "Sources" line. A value you chose yourself is labelled on the card as an estimate and listed in `PROJECT.md` under "Choices made without a published source".
- **Shop preferences already given:** no G-code output unless the item asks for it (thread milling deliberately gives parameters and setup data, not code); the chatter chart was removed on request and stays out; each release keeps its version number and changelog entry.

## Style

- Plain shop language on screen. Short sentences, inch first, metric when the switch says so. Fractions are accepted in every size field (`parseNum`).
- Follow the existing tab pattern: numbered input steps on the left; a results card with the headline numbers, a drawing, warnings on the card, tips folded under the drawing, sources folded into one line, and a "How it's worked out" section showing each formula with the numbers put in.
- Every input needs a `<label for>` or `aria-label`. Pages must fit a 360 px phone, follow the light/dark colour variables, and print a clean setup sheet.
- Look at how a similar feature is already built before adding a new one, and reuse its helpers (`emOpPlan`, `computeEm`, `slotData`, `helixPlan`, `setSlider`, `step`, `mathSteps`…).

## Versions

Every change bumps the version in all six places: `<title>`, `<meta name="version">`, the `#verBadge` text, the `download="rennscot-machining-calculators-v….html"` attribute, `APP_VERSION`, and the changelog summary line. Add a changelog entry (`<h3>vX <span>date</span></h3><ul><li>…</li></ul>`) at the top of the list, written for the shop, not for programmers. New features bump the minor version (5.8, 5.9); fixes bump the patch (5.7.5). `tests/test_syntax.py` checks the places agree.

## Testing

Setup (once per machine or cloud environment):

    pip install -r tests/requirements.txt
    python -m playwright install chromium

Run everything, naming the tabs your change is meant to alter (tab ids: fs em cmp ci rp sf tap ch bolt tm tr gr tt tp hm):

    tests/run_tests.sh --allow em,hm

All tests must pass before you push. Add checks for what you build: a new tab gets added to `TABS`/`ALL` in `tests/common.py` and to the sweep; new formulas get a published worked example in `tests/test_anchors.py` when one exists. Only change an existing anchor when your item is meant to change that number, and say why in the pull request.

## Working through the backlog

- Do one backlog item per branch and pull request. Work on a `claude/` branch; never push to `main`.
- Research before building when the item says so. If the sources can't be reached from your session, or the item needs a decision only the shop can make, don't guess: write the question in the pull request (or in `BACKLOG.md` under the item) and stop.
- When done: tick the item in `BACKLOG.md` with the version and a one-line note, update `PROJECT.md` where the item changes how numbers are worked out, and open a pull request titled `vX.Y: <item>` whose description says what changed, the sources used, anything that's an estimate, and the test results.
