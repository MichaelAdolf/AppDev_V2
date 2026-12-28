import streamlit as st

def render_summary(result):
    with st.container(border=True):
        st.markdown('#### Technisches Gesamtbild')
        st.caption(f'Datenstand: {result.trading_date or "nicht verfügbar"}')
        st.write(result.summary)
