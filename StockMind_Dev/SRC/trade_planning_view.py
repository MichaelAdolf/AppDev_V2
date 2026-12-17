import streamlit as st
from stockmind.application.trade_planning.trade_planning_use_case import TradePlanningUseCase
from stockmind.application.trade_planning.atr_stop_loss_use_case import AtrStopLossUseCase
from stockmind.infrastructure.history.chart_data_repository import ChartDataRepository

def render(symbol,profile_name=None):
    st.subheader('Trade Planning')
    st.caption('Unverbindlicher Long-Trade-Plan in EUR. Es werden keine Käufe oder Verkäufe ausgelöst.')
    try:
        points=ChartDataRepository().load_by_symbol(symbol)
        last=float(points[-1].close_price) if points else 100.0
        has_price=bool(points)
    except Exception as error:
        st.warning(f'Letzter EUR-Kurs nicht verfügbar: {error}')
        last=100.0;has_price=False
    if not has_price:st.info('Kein EUR-Kurs vorhanden. Beispiel-Einstieg 100 € bitte manuell prüfen.')
    capital=st.number_input('Verfügbares Anlagekapital (€)',min_value=1.0,value=10000.0,step=100.0,key=f'plan_capital_{symbol}')
    risk=st.number_input('Risikobudget pro Trade (%)',min_value=.1,max_value=100.0,value=1.0,step=.1,key=f'plan_risk_{symbol}')
    entry=st.number_input('Geplanter Einstiegskurs je Aktie (€)',min_value=.01,value=max(.01,round(last,2)),step=.1,key=f'plan_entry_{symbol}')
    method=st.selectbox('Stop-Loss-Methode',['Manuell','Prozentual','ATR-basiert'],key=f'plan_method_{symbol}')
    try:
        if method=='Manuell':
            stop=st.number_input('Stop-Loss-Kurs (€)',min_value=.01,value=max(.01,round(entry*.95,2)),step=.1,key=f'plan_stop_{symbol}')
        elif method=='Prozentual':
            distance=st.number_input('Stop-Abstand (%)',min_value=.1,max_value=99.0,value=5.0,step=.1,key=f'plan_stop_pct_{symbol}')
            stop=entry*(1-distance/100)
        else:
            atr=AtrStopLossUseCase().load(symbol)
            if atr is None:
                st.warning('ATR nicht berechenbar: mindestens 15 gültige EUR-OHLC-Handelstage erforderlich.')
                return
            multiple=st.number_input('ATR-Multiplikator',min_value=.1,max_value=20.0,value=2.0,step=.1,key=f'plan_atr_mult_{symbol}')
            stop=AtrStopLossUseCase.stop(entry,atr,multiple)
            st.caption(f'ATR(14): {atr:.2f} €')
    except ValueError as error:
        st.warning(str(error));return
    target_method=st.selectbox('Gewinnziel',['StockMind +8 %','Manuell'],key=f'plan_target_method_{symbol}')
    target=entry*1.08 if target_method=='StockMind +8 %' else st.number_input('Zielkurs je Aktie (€)',min_value=.01,value=round(entry*1.08,2),step=.1,key=f'plan_target_{symbol}')
    a,b=st.columns(2)
    buy_fee=a.number_input('Geschätzte Kaufgebühren gesamt (€)',min_value=0.0,value=1.0,key=f'plan_buy_fee_{symbol}')
    sell_fee=b.number_input('Geschätzte Verkaufsgebühren gesamt (€)',min_value=0.0,value=1.0,key=f'plan_sell_fee_{symbol}')
    try:plan=TradePlanningUseCase.calculate(capital,risk,entry,stop,target,buy_fee,sell_fee)
    except ValueError as error:st.warning(str(error));return
    st.divider()
    st.markdown('#### Rechnerischer Handelsplan')
    if plan.quantity==0:st.warning('Mit Kapital, Risikobudget und Gebühren ist keine ganze Aktie möglich.')
    a,b,c=st.columns(3)
    a.metric('Stückzahl',plan.quantity)
    b.metric('Investitionsbetrag',f'{plan.invested_total:,.2f} €')
    c.metric('Kapitalbindung',f'{plan.capital_used_pct:.1f} %')
    a,b,c=st.columns(3)
    a.metric('Stop-Loss',f'{plan.stop_price:.2f} €')
    b.metric('Gewinnziel',f'{plan.target_price:.2f} €')
    c.metric('Risikobudget',f'{plan.risk_budget:.2f} €')
    a,b,c=st.columns(3)
    a.metric('Verlust inkl. Gebühren',f'-{plan.net_loss_at_stop:.2f} €')
    b.metric('Gewinn nach Gebühren',f'{plan.net_profit_at_target:+.2f} €')
    c.metric('CRV nach Gebühren',f'{plan.reward_risk_ratio:.2f} : 1')
    for note in plan.notes:st.caption(note)
