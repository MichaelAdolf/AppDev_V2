import streamlit as st
from stockmind.application.intelligence.analyst_intelligence_use_case import AnalystIntelligenceUseCase
from stockmind.infrastructure.currency.currency_repository import CurrencyRepository

def render(symbol,fundamentals):
 st.subheader('Analyst Intelligence')
 try:currency=CurrencyRepository().load_instrument_currency(symbol)
 except Exception:currency=None
 result=AnalystIntelligenceUseCase.interpret(fundamentals,currency)
 if result is None:st.info('Keine Analystendaten vorhanden.');return
 a,b,c=st.columns(3)
 a.metric('Analystenrating',result.rating)
 suffix=f' {currency}' if currency else ' (Listing-Währung ungeprüft)'
 b.metric('Aktueller Yahoo-Preis',f'{result.current_price:.2f}{suffix}' if result.current_price is not None else '–')
 c.metric('Ø Analystenziel',f'{result.target_price:.2f}{suffix}' if result.target_price is not None else '–')
 st.metric('Rechnerisches Kurspotenzial',f'{result.upside_pct:+.1f} %' if result.upside_pct is not None else '–')
 st.caption(result.description)
