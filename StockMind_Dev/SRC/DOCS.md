# StockMind 3.2.0: What's New and How to Use It

## Daily Report
The first tab presents four action cards: Entry Opportunities, Exit Review, Watch and Portfolio. Below them, the Opportunity Map uses Opportunity Score for tile size and BUY/HOLD/SELL for color. The Portfolio Map uses market value for size and unrealized performance for color. The relevant-stock and daily-change sections show the most important developments.

The sections are visually separated. The dashboard layout is intentionally fixed: no drag-and-drop, free resizing or stored layouts.

## Stock Analysis
1. Company name and key metrics, including score, signal, confidence, historical hit rate and risk.
2. Decision summary across the available profiles and portfolio context.
3. Existing detail tabs for research and technical information.

## Entry and Exit Strategy
The previous combined Strategies tab is split into two main navigation tabs. Existing underlying research and validation use cases remain in place.

### Individual activation
1. Choose a stock and run automatic Individual training.
2. Review the completed validated proposal.
3. Tick the confirmation checkbox to enable the activation button.
4. Click the activation button explicitly to activate the profile. This action can still trigger the existing historical backfill; ticking the checkbox alone does not.

## Jarvis and Node-RED
Where StockMind knows the company name, human-facing speech uses the name instead of a ticker abbreviation. Technical `symbol` identifiers remain unchanged. Verify the relevant API endpoints and the existing Morning Briefing flow after deploying.

## Data and currency
Historical OHLC and indicators remain EUR-normalized. Release 3.2.0 does not require a new currency migration or a five-year rebuild when upgrading from a correctly migrated 3.1.0 installation.

## Backup and verification
Back up the database before installing. Check the dashboard, Individual training confirmation, API, Node-RED, mail and daily refresh after the add-on starts.
