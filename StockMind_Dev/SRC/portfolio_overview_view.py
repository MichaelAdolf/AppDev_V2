from datetime import date
import pandas as pd
import streamlit as st
from components.portfolio_exit_view import render as render_portfolio_exit
from stockmind.application.exit.portfolio_exit_use_case import PortfolioExitUseCase
from stockmind.application.portfolio.add_position_use_case import AddPositionUseCase
from stockmind.application.portfolio.delete_portfolio_use_cases import DeletePurchaseLotUseCase,DeleteTradeUseCase
from stockmind.application.portfolio.portfolio_dashboard_use_case import PortfolioDashboardUseCase
from stockmind.application.portfolio.portfolio_intelligence_use_case import PortfolioIntelligenceUseCase
from stockmind.application.portfolio.portfolio_performance_use_case import PortfolioPerformanceUseCase
from stockmind.application.portfolio.sell_position_use_case import SellPositionUseCase
from stockmind.application.portfolio.update_purchase_lot_use_case import UpdatePurchaseLotUseCase
from stockmind.infrastructure.watchlists.watchlist_repository import WatchlistRepository

def money(v,signed=False):return '–' if v is None else (f'{v:+,.2f} €' if signed else f'{v:,.2f} €')
def pct(v):return '–' if v is None else f'{v:.2%}'

def render(result, decisions):
    st.subheader("Portfolio Overview")
    a,b,c,d=st.columns(4);a.metric('Investiertes Kapital',money(result.invested_amount));b.metric('Aktueller Marktwert',money(result.market_value));c.metric('Unrealisierter P/L',money(result.unrealized_profit,True),pct(result.unrealized_return_pct));d.metric('Realisierter Nettogewinn',money(result.realized_net_profit,True))
    e,f,g=st.columns(3);e.metric('Realisierter Bruttogewinn',money(result.realized_gross_profit,True));f.metric('Gebühren realisiert',money(result.realized_fees));g.metric('Steuern realisiert',money(result.realized_tax_paid))
    s1,s2,s3=st.columns(3);s1.metric('🔴 EXIT REVIEW',sum(x.status=='EXIT_REVIEW' for x in decisions));s2.metric('🟡 WATCH',sum(x.status=='WATCH' for x in decisions));s3.metric('🔵 HOLD',sum(x.status=='HOLD' for x in decisions))
    st.divider()
    st.subheader("Portfoliozusammensetzung")
    priced=[{"Aktie":v.position.symbol,"Marktwert €":v.market_value} for v in result.positions if v.market_value is not None]
    if priced:
        st.bar_chart(pd.DataFrame(priced).set_index("Aktie"))
    else:
        st.info("Keine aktuellen Marktwerte für die Portfoliozusammensetzung verfügbar.")
    if any(v.market_value is None for v in result.positions):
        st.caption("Positionen ohne aktuelle Kursdaten sind in der Grafik nicht enthalten.")
