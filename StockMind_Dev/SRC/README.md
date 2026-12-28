# StockMind 3.2.0

**Personal investment decision support for Home Assistant.**

StockMind combines watchlist screening, EUR-normalized market intelligence, entry strategies, portfolio accounting, exit decisions and a daily action briefing in a local dashboard and API.

## Dashboard
- **Daily Report:** action summary, Opportunity Map, Portfolio Map, relevant stocks and daily changes.
- **Watchlist:** stock screening and BUY/HOLD decisions.
- **Top Movers:** material daily signal and score changes.
- **Portfolio:** purchase lots, current EUR values, gross/net accounting, trade history and Exit Intelligence.
- **Stock Analysis:** stock overview, decision summary and detailed research tabs.
- **Entry Strategy:** standard and trained Individual profiles.
- **Exit Strategy:** research, validation and exit strategy comparison.

## Integrations
- FastAPI for external consumers including Node-RED and Jarvis.
- Streamlit web dashboard.
- SQLite persistence.
- Yahoo Finance prices and historical FX conversion into EUR.
- Optional SMTP Daily Action Briefing.

The Jarvis API can provide company names for speech without changing technical ticker identifiers.

## Important
StockMind is decision support. It does not place broker orders. Portfolio purchase and sale prices are entered in EUR per share. See `DOCS.md` for operating instructions and `CHANGELOG.md` for release history.
