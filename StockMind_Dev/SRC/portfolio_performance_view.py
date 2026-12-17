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

def render(result):
    performance=PortfolioPerformanceUseCase().load();periods={'month':'Dieser Monat','six_months':'Letzte 6 Monate','ytd':'Seit 01.01.','twelve_months':'Letzte 12 Monate','all':'Gesamt'};st.dataframe(pd.DataFrame([{'Zeitraum':label,'Trades':performance[k]['trade_count'],'Gewinner':performance[k]['winner_count'],'Verlierer':performance[k]['loser_count'],'Win Rate %':round(performance[k]['win_rate']*100,1),'Bruttogewinn €':round(performance[k]['gross_profit'],2),'Bruttogewinn %':round(performance[k]['gross_return_pct']*100,2),'Gebühren €':round(performance[k]['fees_paid'],2),'Steuern €':round(performance[k]['tax_paid'],2),'Nettogewinn €':round(performance[k]['net_profit'],2),'Nettogewinn %':round(performance[k]['net_return_pct']*100,2),'Ø Gewinner €':round(performance[k]['average_winner'],2),'Ø Verlierer €':round(performance[k]['average_loser'],2),'Ø Tage':round(performance[k]['average_holding_days'],1)} for k,label in periods.items()]),hide_index=True,width='stretch');st.subheader('Performance nach Entry-Profil');st.dataframe(pd.DataFrame([{'Profil':p.title(),'Trades':v['trade_count'],'Win Rate %':round(v['win_rate']*100,1),'Bruttogewinn €':round(v['gross_profit'],2),'Steuern €':round(v['tax_paid'],2),'Nettogewinn €':round(v['net_profit'],2),'Nettogewinn %':round(v['net_return_pct']*100,2),'Ø Tage':round(v['average_holding_days'],1)} for p,v in performance['by_profile'].items()]),hide_index=True,width='stretch')
