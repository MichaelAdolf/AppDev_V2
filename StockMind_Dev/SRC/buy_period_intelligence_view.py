import streamlit as st
from stockmind.application.intelligence.buy_period_intelligence_use_case import BuyPeriodIntelligenceUseCase

def render(symbol,profile_name):
    st.subheader('BUY-Period Intelligence')
    try:r=BuyPeriodIntelligenceUseCase().load(symbol,profile_name)
    except Exception as error:st.warning(f'BUY-Period Intelligence nicht verfügbar: {error}');return
    with st.container(border=True):
        st.write('**Aktiv**' if r.active else '**Nicht aktiv**')
        st.write(r.explanation)
        if r.start_date is None:return
        a,b,c=st.columns(3)
        a.metric('Alter seit Beginn',f'{r.calendar_age_days} Kalendertage')
        b.metric('BUY-Signaltage',r.buy_signal_count)
        c.metric('60-Tage-Fenster', 'Abgeschlossen' if r.observation_complete else f'{r.observation_days_remaining} Tage verbleibend')
        x,y,z=st.columns(3)
        x.metric('Einstiegskurs EUR',f'{r.entry_price:.2f}' if r.entry_price is not None else '–')
        y.metric('Letzter EUR-Kurs',f'{r.current_price:.2f}' if r.current_price is not None else '–')
        z.metric('Entwicklung seit Beginn',f'{r.return_pct:+.2f} %' if r.return_pct is not None else '–')
        st.caption(f'+8-%-Zielkurs: {r.target_price:.2f} €' if r.target_price is not None else 'Zielkurs nicht verfügbar')
