#!/bin/bash
# Setup script for the Claude Code cloud environment the scheduled task runs in.
# Paste this into the environment's "Setup script" box. It installs Playwright and the Chromium the tests drive.
set -e
pip install --quiet "playwright>=1.44"
python -m playwright install --with-deps chromium || python -m playwright install chromium
