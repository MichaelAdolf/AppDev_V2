import streamlit as st
from stockmind.application.intelligence.fundamental_interpretation_use_case import FundamentalInterpretationUseCase

def render(fundamentals):
    st.subheader('Fundamental Intelligence')
    result=FundamentalInterpretationUseCase.interpret(fundamentals)
    if result is None:
        st.info('Keine Fundamentaldaten für eine Interpretation vorhanden.')
        return
    with st.container(border=True):
        st.markdown('**Fundamentales Gesamtbild**')
        st.write(result.summary)
        st.caption(result.limitations)
    for start in range(0,len(result.dimensions),2):
        cols=st.columns(2)
        for col,dimension in zip(cols,result.dimensions[start:start+2]):
            with col:
                with st.container(border=True):
                    st.markdown(f'#### {dimension.title}')
                    st.markdown(f'**{dimension.status}**')
                    for label,value in dimension.metrics:
                        st.write(f'{label}: {value}')
                    st.caption(dimension.explanation)
