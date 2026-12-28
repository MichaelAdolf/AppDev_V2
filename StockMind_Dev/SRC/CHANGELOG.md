# StockMind Changelog

## [3.2.0] - 2026-12-12

### Added
- **Daily Report dashboard (UI4)** as the first Streamlit tab.
- Decision-focused KPI cards for Entry Opportunities, Exit Review, Watch and Portfolio.
- Watchlist Opportunity Map: tile size reflects Opportunity Score; color reflects entry decision.
- Portfolio Map: tile size reflects market value; color reflects unrealized return.
- Prioritized relevant-stock cards and a compact Daily Changes feed.
- Shared dark dashboard styling and refresh/data-status presentation.
- Separate top-level **Entry Strategy** and **Exit Strategy** tabs (UI5).
- Additive `company_name` support in Jarvis-facing StockMind API responses (API1), while preserving `symbol`.

### Changed
- Daily Report now separates its four main sections with horizontal dividers.
- Stock Analysis shows the stock overview first, decision summary second, and detail tabs afterwards.
- Individual Strategy training keeps the completed proposal available while the activation confirmation is selected.
- Jarvis-facing speech prefers company names over ticker abbreviations where known.

### Fixed
- Streamlit Session State conflict between the training-stock selector and stored training result.
- Confirmation checkbox no longer attempts to mutate an instantiated widget key.
- Proposal state is bound to the trained stock and activation requires an explicit button click.

### Compatibility
- No changes to the trading rules, portfolio accounting, SQLite schema, EUR market-data calculations or daily refresh contract in this release.
- Existing API `symbol` fields remain unchanged; `company_name` is additive.
- No changes to Piper TTS, Jarvis WebSocket transport or Flutter playback.

### Upgrade notes
1. Back up the SQLite database and export current Node-RED flows.
2. Ensure UI4, UI5, the UI5 Session State fix, and API1 have been integrated and tested.
3. Update the add-on version to `3.2.0` and rebuild its image.
4. Validate Daily Report, Stock Analysis, Entry/Exit tabs and Individual activation UI.
5. Test one Jarvis StockMind query and one prepared Morning Briefing.
6. Verify the daily refresh and mail flow still work.

**No EUR history rebuild or database migration is required solely for 3.2.0.**
