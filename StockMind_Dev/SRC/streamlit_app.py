import streamlit as st

from components.daily_report_view import render as render_daily_report
from components.portfolio_view import render as render_portfolio
from components.stock_decision_summary import render as render_stock_decision_summary
from components.stock_detail_view import render as render_stock_detail
from components.strategy_center_view import render_entry as render_entry_strategy, render_exit as render_exit_strategy
from components.top_movers_view import render as render_top_movers
from components.watchlist_view import render as render_watchlist
from components.stockmind_theme import apply_stockmind_theme
from stockmind.application.strategy.fitted_profile_signal_use_case import FittedProfileSignalUseCase
from stockmind.application.watchlists.add_stock_use_case import AddStockUseCase
from stockmind.application.watchlists.remove_stock_use_case import RemoveStockUseCase
from stockmind.infrastructure.strategy.fitted_profile_repository import FittedProfileRepository
from stockmind.infrastructure.watchlists.watchlist_repository import WatchlistRepository

st.set_page_config(page_title="StockMind", page_icon="📈", layout="wide")
apply_stockmind_theme()
st.title("📈 StockMind")

# Sidebar: daily operating context
st.sidebar.header("StockMind")
entries = [item for item in WatchlistRepository().load_all() if item.active]
labels = {f"{item.company_name} ({item.symbol})": item.symbol for item in entries}

if labels:
    selected_label = st.sidebar.selectbox(
        "Aktie auswählen",
        list(labels),
        key="sidebar_stock_selection",
    )
    selected_symbol = labels[selected_label]
else:
    selected_symbol = None
    st.sidebar.info("Noch keine aktive Watchlist-Aktie vorhanden.")

profile_options = ["conservative", "balanced", "aggressive"]
if selected_symbol and FittedProfileRepository().load_active(selected_symbol):
    profile_options.append("individual")

profile = st.sidebar.selectbox(
    "Profil",
    profile_options,
    index=min(1, len(profile_options) - 1),
    key="sidebar_profile_selection",
)

if profile == "individual" and selected_symbol:
    fitted = FittedProfileSignalUseCase().evaluate(selected_symbol)
    st.sidebar.caption(
        f"{fitted.strategy_name} · Signal {fitted.signal} · "
        f"{fitted.matched_conditions}/{fitted.required_conditions} Bedingungen"
    )

st.sidebar.divider()
st.sidebar.subheader("📋 Watchlist verwalten")
new_symbol = st.sidebar.text_input("Aktie hinzufügen", value="")
if st.sidebar.button("➕ Hinzufügen"):
    if new_symbol.strip():
        added = AddStockUseCase().execute(new_symbol)
        if added:
            st.sidebar.success(f"{new_symbol.upper()} hinzugefügt.")
        else:
            st.sidebar.warning("Aktie bereits vorhanden.")
        st.rerun()

all_entries = WatchlistRepository().load_all()
if all_entries:
    selected_remove = st.sidebar.selectbox(
        "Aktie entfernen",
        [item.symbol for item in all_entries],
    )
    if st.sidebar.button("➖ Entfernen"):
        RemoveStockUseCase().execute(selected_remove)
        st.sidebar.success(f"{selected_remove} entfernt.")
        st.rerun()

# Main navigation
daily_tab, watchlist_tab, movers_tab, portfolio_tab, stock_tab, entry_tab, exit_tab = st.tabs([
    "◈ Daily Report",
    "🏆 Watchlist",
    "📈 Top Movers",
    "💼 Portfolio",
    "🔎 Aktienanalyse",
    "🧪 Entry Strategy",
    "🚪 Exit Strategy",
])

# Existing dashboards still require one of the three standard profiles.
standard_profile = profile
with daily_tab:
    render_daily_report(standard_profile)
with watchlist_tab:
    render_watchlist(standard_profile)

with movers_tab:
    render_top_movers(standard_profile)

with portfolio_tab:
    render_portfolio()

with stock_tab:
    if not selected_symbol:
        st.info("Bitte zuerst eine Aktie in die Watchlist aufnehmen.")
    else:
        render_stock_detail(
            profile_name=standard_profile,
            symbol=selected_symbol,
            decision_renderer=lambda: render_stock_decision_summary(selected_symbol, profile),
        )
with entry_tab:
    render_entry_strategy()
with exit_tab:
    render_exit_strategy()
