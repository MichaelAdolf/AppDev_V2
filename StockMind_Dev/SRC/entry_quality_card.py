import streamlit as st
from stockmind.application.intelligence.entry_quality_use_case import EntryQualityUseCase

def render(symbol):
    st.subheader('Entry Quality')
    try:r=EntryQualityUseCase().load(symbol)
    except Exception as error:st.warning(f'Entry Quality nicht verfügbar: {error}');return
    with st.container(border=True):
        st.metric('Technisches Timing',r.quality)
        st.caption(f'Bestätigte Faktoren: {r.favorable_count}/{r.evaluated_count} · Stand: {r.trading_date or "–"}')
        for reason in r.reasons:st.write('• '+reason)
        st.caption(r.warning)
