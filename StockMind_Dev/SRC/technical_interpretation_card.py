import streamlit as st

def render_interpretation(interpretation):
    if interpretation is None:return
    with st.container(border=True):
        st.markdown(f'**{interpretation.name}: {interpretation.status}**')
        value='–' if interpretation.value is None else f'{interpretation.value:.2f}'
        change='' if interpretation.change is None else f' · Δ {interpretation.change:+.2f}'
        st.caption(f'Aktueller Wert: {value}{change}')
        st.write(interpretation.explanation)
