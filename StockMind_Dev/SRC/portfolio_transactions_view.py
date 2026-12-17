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
    sections = st.tabs(["Kauf hinzufügen", "Kauftranchen verwalten", "Position verkaufen", "Trade History"])
    with sections[0]:
        watch=[x for x in WatchlistRepository().load_all() if x.active];labels={f'{x.company_name} ({x.symbol})':x.symbol for x in watch}
        if not labels:st.warning('Keine aktiven Watchlist-Aktien.')
        else:
         with st.form('add_portfolio_lot'):
          label=st.selectbox('Aktie',list(labels));purchase_date=st.date_input('Kaufdatum',date.today());c1,c2,c3=st.columns(3);price=c1.number_input('Kaufpreis je Aktie (€)',min_value=.01);quantity=c2.number_input('Stückzahl',min_value=.0001,format='%.4f');fees=c3.number_input('Kaufgebühren gesamt (€)',min_value=0.0);st.info(f'Kaufwert gesamt: {money(price*quantity)} · Investiertes Kapital: {money(price*quantity+fees)}');profile=st.selectbox('Entry-Profil',['conservative','balanced','aggressive','individual'],index=1);note=st.text_area('Notiz');submit=st.form_submit_button('Kauf hinzufügen',type='primary')
         if submit:AddPositionUseCase().execute(labels[label],purchase_date,price,quantity,fees,profile,note);st.success('Kauf hinzugefügt.');st.rerun()
    with sections[1]:
        lots=[(view,lot) for view in result.positions for lot in view.lots]
        if not lots:st.info('Keine Kauftranchen vorhanden.')
        else:
         choices={f'{view.position.symbol} · {lot.purchase_date} · {lot.quantity:g} Stück zu {lot.purchase_price:.2f} € je Aktie':lot.id for view,lot in lots};selected=st.selectbox('Kauftranche',list(choices));lot=next(x for _,x in lots if x.id==choices[selected])
         with st.form('edit_portfolio_lot'):
          purchase_date=st.date_input('Kaufdatum',date.fromisoformat(lot.purchase_date));c1,c2,c3=st.columns(3);price=c1.number_input('Kaufpreis je Aktie (€)',min_value=.01,value=float(lot.purchase_price));quantity=c2.number_input('Stückzahl',min_value=.0001,value=float(lot.quantity),format='%.4f');fees=c3.number_input('Kaufgebühren gesamt (€)',min_value=0.0,value=float(lot.purchase_fees));st.info(f'Kaufwert gesamt: {money(price*quantity)} · Investiertes Kapital: {money(price*quantity+fees)}');profiles=['conservative','balanced','aggressive','individual'];profile=st.selectbox('Entry-Profil',profiles,index=profiles.index(lot.entry_profile) if lot.entry_profile in profiles else 1);note=st.text_area('Notiz',lot.note);save=st.form_submit_button('Änderungen speichern')
         if save:UpdatePurchaseLotUseCase().execute(lot.id,purchase_date,price,quantity,fees,profile,note);st.success('Kauftranche aktualisiert.');st.rerun()
         confirm=st.checkbox('Kauftranche dauerhaft löschen.');
         if st.button('Kauftranche löschen',disabled=not confirm):DeletePurchaseLotUseCase().execute(lot.id);st.rerun()
    with sections[2]:
        if not result.positions:st.info('Keine offene Position vorhanden.')
        else:
         choices={f'{x.position.company_name} ({x.position.symbol}) · {x.position.quantity:g} Stück':x.position.id for x in result.positions};label=st.selectbox('Position',list(choices));view=next(x for x in result.positions if x.position.id==choices[label]);sale_date=st.date_input('Verkaufsdatum',date.today());c1,c2,c3=st.columns(3);price=c1.number_input('Verkaufspreis je Aktie (€)',min_value=.01);fees=c2.number_input('Verkaufsgebühren gesamt (€)',min_value=0.0);tax=c3.number_input('Tatsächlich belastete Steuern gesamt (€)',min_value=0.0,help='Kapitalertragsteuer, Solidaritätszuschlag und ggf. Kirchensteuer laut Brokerabrechnung.');preview=SellPositionUseCase.preview(view.position,price,fees,tax);st.subheader('Verkaufsabrechnung');st.dataframe(pd.DataFrame([{'Position':'Kaufwert gesamt','Betrag':money(preview['purchase_value'])},{'Position':'Verkaufserlös brutto','Betrag':money(preview['sale_value'])},{'Position':'Bruttogewinn','Betrag':money(preview['gross_profit'],True)},{'Position':'Gebühren Kauf + Verkauf','Betrag':money(preview['total_fees'])},{'Position':'Steuern','Betrag':money(preview['tax_paid'])},{'Position':'Nettoerlös','Betrag':money(preview['net_sale_proceeds'])},{'Position':'Nettogewinn','Betrag':money(preview['net_profit'],True)},{'Position':'Nettogewinn %','Betrag':pct(preview['net_return_pct'])}]),hide_index=True,width='stretch');reason=st.selectbox('Exit-Grund',['MANUAL','TARGET_REACHED','TIME_LIMIT','STOP_LOSS','SIGNAL_DETERIORATION']);note=st.text_area('Verkaufsnotiz');confirm=st.checkbox('Ich bestätige den vollständigen Verkauf dieser Position.')
         if st.button('Position vollständig verkaufen',type='primary',disabled=not confirm):trade=SellPositionUseCase().execute(choices[label],sale_date,price,fees,tax,reason,note);st.success(f'Trade abgeschlossen. Nettogewinn: {money(trade.net_profit,True)}');st.rerun()
    with sections[3]:
        if not result.trades:st.info('Noch keine abgeschlossenen Trades.')
        else:
         st.dataframe(pd.DataFrame([{'Aktie':f'{t.company_name} ({t.symbol})','Kaufdatum':t.purchase_date,'Verkaufsdatum':t.sale_date,'Tage':t.holding_days,'Kaufpreis/Aktie €':round(t.purchase_price,2),'Stückzahl':t.quantity,'Kaufwert €':round(t.purchase_value,2),'Kaufgebühr €':round(t.purchase_fees,2),'Verkaufspreis/Aktie €':round(t.sale_price,2),'Verkaufserlös €':round(t.sale_value,2),'Verkaufsgebühr €':round(t.sale_fees,2),'Bruttogewinn €':round(t.gross_profit,2),'Bruttogewinn %':round(t.gross_return_pct*100,2),'Steuern €':round(t.tax_paid,2),'Nettogewinn €':round(t.net_profit,2),'Nettogewinn %':round(t.net_return_pct*100,2),'Profil':t.entry_profile,'Exit-Grund':t.exit_reason} for t in result.trades]),hide_index=True,width='stretch');choices={f'{t.symbol} · {t.sale_date} · {t.net_profit:+.2f} € Nettogewinn':t.id for t in result.trades};selected=st.selectbox('Fehlerhaften Trade löschen',list(choices));confirm=st.checkbox('Trade dauerhaft löschen.');
         if st.button('Trade löschen',disabled=not confirm):DeleteTradeUseCase().execute(choices[selected]);st.rerun()
