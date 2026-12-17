import streamlit as st
from stockmind.application.portfolio.portfolio_dashboard_use_case import PortfolioDashboardUseCase
from stockmind.application.portfolio.portfolio_intelligence_use_case import PortfolioIntelligenceUseCase
from stockmind.application.exit.portfolio_exit_use_case import PortfolioExitUseCase
from components.portfolio_overview_view import render as render_overview
from components.portfolio_positions_view import render as render_positions
from components.portfolio_transactions_view import render as render_transactions
from components.portfolio_performance_view import render as render_performance

def render():
    st.header("Portfolio")
    st.caption("Käufe und Verkäufe in EUR je Aktie. Die Buchungslogik bleibt unverändert.")
    result=PortfolioDashboardUseCase().load()
    intelligence=PortfolioIntelligenceUseCase().load()
    decisions=PortfolioExitUseCase().load()
    tab1,tab2,tab3=st.tabs(["📊 Portfolio Overview","💳 Transaktionen","📚 Performance"])
    with tab1:
        render_overview(result,decisions)
        st.divider()
        render_positions(result,intelligence,decisions)
    with tab2:
        render_transactions(result)
    with tab3:
        render_performance(result)
