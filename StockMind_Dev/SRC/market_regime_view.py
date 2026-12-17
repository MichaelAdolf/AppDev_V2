import streamlit as st
from stockmind.application.intelligence.market_regime_use_case import MarketRegimeUseCase

@st.cache_data(ttl=900, show_spinner=False)
def _load_regime(symbol):
    return MarketRegimeUseCase().load(symbol)

def render(symbol, profile_comparison=None):
    st.subheader('Market Regime Intelligence')
    try:result=_load_regime(symbol)
    except Exception as error:
        st.warning(f'Marktregime nicht verfügbar: {error}')
        return
    labels={'RANGE_MARKET':'Seitwärtsmarkt','EMERGING_TREND':'Trend im Aufbau','ESTABLISHED_TREND':'Etablierter Trend','LATE_TREND':'Sehr ausgeprägter Trend','TRANSITION':'Übergangsphase','UNKNOWN':'Nicht bestimmbar'}
    with st.container(border=True):
        st.markdown(f'### {labels.get(result.regime,result.regime)}')
        st.caption(f'Datenstand: {result.trading_date or "nicht verfügbar"}')
        a,b,c,d=st.columns(4)
        a.metric('Trendrichtung',result.direction)
        b.metric('Trendstärke',result.trend_strength)
        c.metric('Momentum',result.momentum)
        d.metric('Volatilitätsumfeld',result.volatility)
        st.write(result.explanation)
        with st.expander('Messwerte und Klassifikationsgrundlage'):
            for line in result.evidence:st.write('• '+line)
            st.caption('Regimeklassifikation aus ADX, +DI/−DI, MACD, SMA20/SMA50 und Bollinger-Bandbreite. Keine Änderung der Strategie-Signale.')
    if profile_comparison is not None and getattr(profile_comparison,'entries',None):
        st.markdown('#### Aktuelle Entscheidungen der Entry-Profile')
        st.caption('Die folgenden Signale stammen unverändert aus den bestehenden StockMind-Profilen.')
        for entry in profile_comparison.entries:
            st.write(f'**{entry.profile_name.title()}**: {entry.signal} · Score {entry.score:.1f}')
