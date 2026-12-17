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

def render(result, intelligence, decisions):
    st.subheader("Position Intelligence & offene Positionen")
    if result.positions:
        for view in result.positions:
            with st.expander(f"{view.position.company_name} ({view.position.symbol}) · {view.position.quantity:g} Stück · P/L {money(view.unrealized_profit, True)}"):
                a,b,c=st.columns(3)
                a.metric("Ø Kaufpreis",money(view.position.purchase_price))
                b.metric("Aktueller Kurs",money(view.current_price))
                c.metric("Marktwert",money(view.market_value))
                st.caption(f"Profil: {view.position.entry_profile} · {len(view.lots)} Kauftranchen")
                if view.lots:
                    st.dataframe(pd.DataFrame([{"Datum":lot.purchase_date,"Stückzahl":lot.quantity,"Kaufpreis €":lot.purchase_price,"Gebühren €":lot.purchase_fees,"Profil":lot.entry_profile} for lot in view.lots]),hide_index=True,width="stretch")
                matching=next((d for d in decisions if d.symbol.upper()==view.position.symbol.upper()),None)
                if matching:
                    st.write(f"**Exit-Status:** {matching.status}")
                    st.caption(f"{matching.action_text} · Gründe: {', '.join(matching.reasons) or 'keine'}")
    st.divider()
    st.subheader("Entwicklung seit Einstieg")
    if not intelligence:st.info('Noch keine offenen Positionen vorhanden.')
    for x in intelligence:
     icon='🔴' if x.attention_level=='CRITICAL' else '🟡' if x.attention_level=='ATTENTION' else '🔵'
     with st.container(border=True):
      st.subheader(f'{icon} {x.company_name} ({x.symbol})');c1,c2,c3,c4=st.columns(4);c1.metric('Aktueller P/L',money(x.unrealized_profit,True),pct(x.unrealized_return_pct));c2.metric('+8-%-Zielkurs je Aktie',money(x.target_price));c3.metric('Verbleibende Tage',x.remaining_strategy_days);c4.metric('Handlungsstatus',x.attention_level)
      if x.attention_reasons:st.warning('Prüfhintergrund: '+', '.join(x.attention_reasons))
      changed=[]
      if x.score_change is not None and abs(x.score_change)>=0.1:changed.append(f'Score {x.entry_score:.1f} → {x.current_score:.1f} ({x.score_change:+.1f})')
      if x.confidence_change is not None and abs(x.confidence_change)>=.01:changed.append(f'Confidence {x.entry_confidence:.1%} → {x.current_confidence:.1%} ({x.confidence_change:+.1%})')
      if x.entry_risk!=x.current_risk:changed.append(f'Risiko {x.entry_risk} → {x.current_risk}')
      if x.entry_signal!=x.current_signal:changed.append(f'Signal {x.entry_signal} → {x.current_signal}')
      st.caption('Relevante Veränderungen: '+('; '.join(changed) if changed else 'keine wesentliche Veränderung seit Einstieg.'))
      with st.expander('Alle Kennzahlen seit Einstieg'):
       st.dataframe(pd.DataFrame([{'Kennzahl':'Opportunity Score','Einstieg':x.entry_score,'Heute':x.current_score,'Delta':x.score_change},{'Kennzahl':'Confidence','Einstieg':x.entry_confidence,'Heute':x.current_confidence,'Delta':x.confidence_change},{'Kennzahl':'Risiko','Einstieg':x.entry_risk,'Heute':x.current_risk,'Delta':''},{'Kennzahl':'Signal','Einstieg':x.entry_signal,'Heute':x.current_signal,'Delta':''}]),hide_index=True,width='stretch')
    st.divider()
    st.subheader("Exit Entscheidungen")
    render_portfolio_exit()
