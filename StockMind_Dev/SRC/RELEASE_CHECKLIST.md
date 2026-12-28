# Release Checklist: StockMind 3.2.0

- [ ] Commit the current tested application baseline.
- [ ] Back up `/share/stockmind/stockmind.db` (or your configured database path).
- [ ] Export the active Node-RED flows.
- [ ] Confirm the UI5 Session State fix is installed.
- [ ] Run `python scripts/prepare_release_3_2_0.py` from the add-on root.
- [ ] Inspect `config.yaml`, `run.sh`, `README.md`, `DOCS.md`, `CHANGELOG.md`.
- [ ] Run the existing UI5, API1, portfolio, exit and mail tests.
- [ ] Build and install the 3.2.0 Home Assistant add-on image.
- [ ] Verify Streamlit Daily Report and its maps, stock analysis and separate Entry/Exit tabs.
- [ ] Check the Individual confirmation checkbox and activation button (avoid unintended activation).
- [ ] Verify the Jarvis company-name speech output and Morning Briefing.
- [ ] Run and verify the daily refresh and Daily Mail once.
- [ ] Commit and tag `stockmind-v3.2.0` after successful deployment.

No database schema migration or historical FX rebuild is part of this release.
