# Rennscot MFG Machining Calculators

Speeds, feeds, cycles and checks for the shop's mills and lathes, plus a Tool importer that turns a Helical or Harvey product page into a hyperMILL tool file. It's one self-contained HTML file, `index.html`, with no install and no outside dependencies.

| File | What it is |
|---|---|
| `index.html` | The calculator (current version in its header and changelog) |
| `PROJECT.md` | What every tab does, where the numbers come from, history, known gaps |
| `BACKLOG.md` | The work list, top to bottom |
| `CLAUDE.md` | Rules Claude follows when it works on this repository |
| `tests/` | Browser tests that every change must pass (`tests/run_tests.sh`) |
| `automation/` | The prompt and setup script for the nightly Claude Code task |

## Using it

Download `index.html` from `main`, rename it `rennscot-machining-calculators-v<version>.html`, and put it on SharePoint. Users download it and open it in Chrome or Edge. Setups travel as saved files (Save and Open in the header).

## Letting Claude work through the backlog every night

A Claude Code cloud scheduled task can take the next backlog item each night, build it, run the tests and open a pull request for you to review. Nothing reaches `main` until you merge it.

**1. Put this folder on GitHub.** Create a private repository (for example `rennscot-calculators`). On its page choose *uploading an existing file*, drag in everything in this folder, including the `tests` and `automation` folders, and commit to `main`.

**2. Connect GitHub to Claude Code.** Open claude.ai/code and connect your GitHub account when it asks, so cloud sessions can clone the repository.

**3. Make a cloud environment for the tests.** In the environment selector at claude.ai/code, create an environment named `rennscot-tests`:
- **Network access:** keep package managers allowed. The tests need Chromium, which Playwright downloads during setup. If the setup log shows that download blocked, switch to Custom, keep "include the default list of package managers" ticked, and add the host the log names (Playwright normally uses `cdn.playwright.dev` and `playwright.download.prss.microsoft.com`).
- **Setup script:** paste the contents of `automation/environment-setup.sh`.

**4. Create the scheduled task.** At claude.ai/code/routines, click **New task** (or **New routine**), and choose **Set up manually** if asked:
- **Name:** `Rennscot calculator backlog`
- **Prompt:** paste the prompt from `automation/scheduled-task-prompt.md`.
- **Trigger:** Schedule, daily, a few minutes past the hour (for example 2:07 AM), since runs set exactly on the hour can start late.
- **Repository:** the repository from step 1. **Environment:** `rennscot-tests`.
- **Connectors:** remove the ones it doesn't need (it needs none).
- Click **Create**, then **Run now** to try it once.

**5. Each morning.** Open the task's run history or the repository's pull requests. Read the description, try the calculator from the pull request's branch, and merge it if it's right, or comment and close it if not. A run that needs a decision from you opens a pull request with its questions instead of guessing; answer by editing the item in `BACKLOG.md` on `main`.

Runs count against your Claude plan's usage. To stop the nightly runs, switch the task off on its page.

**After merging:** update the SharePoint copy as in "Using it". The shared Claude page doesn't update itself; ask Claude in a chat to republish it from the new `index.html`.

## Running the tests yourself

    pip install -r tests/requirements.txt
    python -m playwright install chromium
    tests/run_tests.sh --allow em,hm     # name the tabs a change is meant to alter

`test_compare.py` compares every tab's results with `main`; any tab not named in `--allow` must come out identical.
