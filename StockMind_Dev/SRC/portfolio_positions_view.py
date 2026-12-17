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
    st.subheader('Position Intelligence')
    by_id={x.position_id:x for x in intelligence}
    by_symbol={x.symbol.upper():x for x in decisions}
    if not result.positions:
        st.info('Noch keine offenen Positionen vorhanden.')
        return
    for view in result.positions:
        pos=view.position
        item=by_id.get(pos.id)
        decision=by_symbol.get(pos.symbol.upper())
        status=decision.status if decision else 'UNAVAILABLE'
        with st.expander(f'{pos.company_name} ({pos.symbol}) · {pos.quantity:g} Stück · {status} · P/L {money(view.unrealized_profit,True)}'):
            a,b,c,d=st.columns(4)
            a.metric('Stückzahl',f'{pos.quantity:g}')
            b.metric('Ø Kaufpreis',money(pos.purchase_price))
            c.metric('Aktueller Kurs',money(view.current_price))
            d.metric('Marktwert',money(view.market_value))
            a,b,c=st.columns(3)
            a.metric('Investiert inkl. Gebühren',money(view.invested_amount))
            b.metric('Unrealisierter P/L',money(view.unrealized_profit,True),pct(view.unrealized_return_pct))
            c.metric('Exit-Entscheidung',status)
            if decision:
                st.caption(f"Strategie: {decision.strategy_name} · Validierung: {decision.validation_status}")
                st.write(decision.action_text)
                if decision.reasons:st.warning('Exit-Gründe: '+', '.join(decision.reasons))
            else:st.info('Keine Exit-Entscheidung für diese Position verfügbar.')
            st.markdown('**Kauftranchen**')
            if view.lots:
                st.dataframe(pd.DataFrame([{'Datum':lot.purchase_date,'Stückzahl':lot.quantity,'Kaufpreis €':lot.purchase_price,'Gebühren €':lot.purchase_fees,'Profil':lot.entry_profile} for lot in view.lots]),hide_index=True,width='stretch')
            else:st.caption('Keine Kauftranchen vorhanden.')
            st.markdown('**Entwicklung seit Einstieg**')
            if item:
                a,b,c=st.columns(3)
                a.metric('Haltedauer',f'{item.holding_days} Tage')
                b.metric('Zielkurs (+8 %, produktiv)',money(item.target_price))
                c.metric('Aufmerksamkeitsstatus',item.attention_level)
                if item.attention_reasons:st.caption('Prüfhintergrund: '+', '.join(item.attention_reasons))
                st.dataframe(pd.DataFrame([
                    {'Kennzahl':'Opportunity Score','Einstieg':item.entry_score,'Heute':item.current_score,'Änderung':item.score_change},
                    {'Kennzahl':'Confidence','Einstieg':item.entry_confidence,'Heute':item.current_confidence,'Änderung':item.confidence_change},
                    {'Kennzahl':'Risiko','Einstieg':item.entry_risk,'Heute':item.current_risk,'Änderung':None},
                    {'Kennzahl':'Legacy-Signal','Einstieg':item.entry_signal,'Heute':item.current_signal,'Änderung':None},
                ]),hide_index=True,width='stretch')
            else:st.caption('Keine historischen Position-Intelligence-Daten verfügbar.')
