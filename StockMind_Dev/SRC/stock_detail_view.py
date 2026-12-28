import pandas as pd
import streamlit as st

from stockmind.application.dashboard.use_cases.stock_detail_dashboard_use_case import (
    StockDetailDashboardUseCase
)

from components.price_chart import render as render_price_chart
from components.current_price_chart import render as render_current_price_chart
from components.buy_period_history_chart import render as render_buy_period_history_chart
from components.opportunity_history_view import render as render_opportunity_history
from components.period_quality_view import render as render_period_quality
from components.score_calibration_view import render as render_score_calibration
from components.decision_intelligence_view import render as render_decision_intelligence
from components.technical_fundamental_view import render as render_technical_fundamental
from components.data_status_view import render as render_data_status
from components.glossary_view import render as render_glossary

from stockmind.application.intelligence.technical_interpretation_use_case import TechnicalInterpretationUseCase
from components.technical_interpretation_card import render_interpretation
from components.technical_summary_view import render_summary
from components.market_regime_view import render as render_market_regime
from components.entry_quality_card import render as render_entry_quality
from components.buy_period_intelligence_view import render as render_buy_period_intelligence
from components.historical_entry_timing_view import render as render_historical_entry_timing
from components.configurable_target_research_view import render as render_configurable_target_research
from components.fundamental_intelligence_view import render as render_fundamental_intelligence
from components.news_intelligence_view import render as render_news_intelligence
from components.analyst_intelligence_view import render as render_analyst_intelligence

from components.indicator_charts import (
    render_rsi_chart,
    render_macd_chart,
    render_adx_chart,
    render_stochastic_chart
)

from components.buy_periods_view import (
    render as render_buy_periods
)

from components.profile_comparison_view import (
    render as render_profile_comparison
)

from stockmind.application.dashboard.use_cases.profile_comparison_dashboard_use_case import (
    ProfileComparisonDashboardUseCase
)

from stockmind.application.dashboard.use_cases.fundamental_dashboard_use_case import (
    FundamentalDashboardUseCase
)

from stockmind.application.dashboard.use_cases.buy_period_dashboard_use_case import (
    BuyPeriodDashboardUseCase
)

def render(
    profile_name: str,
    symbol: str,
    decision_renderer=None,
):

    dashboard = (
        StockDetailDashboardUseCase()
        .load(
            profile_name=profile_name,
            symbol=symbol
        )
    )

    st.header(f"📈 {dashboard.company_name} ({dashboard.symbol})")
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Opportunity Score", round(dashboard.score, 2), help="Gesamtbewertung der aktuellen Opportunity; keine Renditewahrscheinlichkeit.")
    col2.metric("Entry-Status", dashboard.entry_status)
    col3.metric("Confidence", f"{dashboard.confidence:.1%}", help="Modellvertrauen aus Regeln und historischer Evidenz.")
    col4.metric("BUY-Perioden Trefferquote", f"{dashboard.period_target_hit_rate:.1%}", help="Anteil vollständiger BUY-Perioden mit +8 % innerhalb 60 Kalendertagen.")
    col5.metric("Risiko", dashboard.risk_level)
    evidence_label = "BUY-Perioden" if dashboard.historical_source == "BUY_PERIODS" else "Setup-Fallback"
    st.caption(f"Verwendete historische Evidenz: {evidence_label}")
    render_data_status(dashboard.data_status)
    st.divider()
    if decision_renderer is not None:
        decision_renderer()
        st.divider()

    # UI9: one compact context summary; full explanations live in detail tabs.
    st.caption("Market Regime und Entry Quality im jeweiligen Research-Tab ausführlich erklärt.")
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Übersicht", "📈 Technische Analyse", "🎯 Entry Intelligence",
        "🏦 Fundamentals & Sentiment", "📚 Historie & Methodik",
    ])
    with tab1:
        st.subheader("Aktuelle Einschätzung")
        if dashboard.entry_status == "ENTRY_SIGNAL":
            st.success("Bestätigtes Entry Signal")
        elif dashboard.entry_status == "WATCH":
            st.info("Beobachtenswerter Einstiegskandidat")
        else:
            st.info("Aktuell kein bestätigtes Entry Signal")
        st.write(dashboard.entry_reason)
        st.write(dashboard.summary or "Keine Zusammenfassung vorhanden.")
        render_decision_intelligence(dashboard)
        with st.expander("Erfüllte und nicht erfüllte Kriterien", expanded=False):
            st.markdown("**Erfüllte Kriterien**")
            for item in dashboard.strengths or []:
                st.write("✓ " + str(item))
            st.markdown("**Nicht erfüllte Kriterien**")
            for item in dashboard.weaknesses or []:
                st.write("• " + str(item))
        st.divider()
        render_current_price_chart(dashboard.symbol)
        if st.button('🎯 Trade im Portfolio planen',key=f'ui12_plan_{dashboard.symbol}'):
            st.session_state['sm_trade_planning_symbol']=dashboard.symbol
            st.session_state['sm_page']='Portfolio'
            st.info('Portfolio öffnen und den Tab Trade Planning auswählen. Die Aktie ist vorgemerkt.')

    with tab2:
        st.subheader("Technische Indikatoren")
        try:
            technical = TechnicalInterpretationUseCase().load(dashboard.symbol)
        except Exception as error:
            technical = None
            st.warning(f"Technische Interpretation nicht verfügbar: {error}")
        if technical is not None:
            render_summary(technical)
        render_market_regime(dashboard.symbol)
        show_period_markers = st.toggle(
            "Historische BUY-Perioden anzeigen",
            value=False,
            help=(
                "Zeigt am Beginn jeder BUY-Periode einen Marker. "
                "Grün = Ziel erreicht, Rot = Ziel nicht erreicht, "
                "Grau = Beobachtungszeitraum offen."
            ),
            key=f"indicator_period_markers_{dashboard.symbol}_{profile_name}",
        )
        indicator_periods = []
        if show_period_markers:
            indicator_periods = BuyPeriodDashboardUseCase().load(
                symbol=dashboard.symbol,
                profile_name=profile_name,
                analysis_period="5y",
                max_gap_days=3,
            ).periods

        st.subheader("Kurschart")
        render_price_chart(
            dashboard.symbol,
            periods=indicator_periods,
        )
        if technical is not None:
            render_interpretation(technical.indicators.get('Bollinger'))
            render_interpretation(technical.indicators.get('Moving Averages'))
        st.divider()
        render_rsi_chart(
            dashboard.symbol,
            periods=indicator_periods,
        )
        if technical is not None:
            render_interpretation(technical.indicators.get('RSI'))
        st.divider()
        render_macd_chart(
            dashboard.symbol,
            periods=indicator_periods,
        )
        if technical is not None:
            render_interpretation(technical.indicators.get('MACD'))
        st.divider()
        render_adx_chart(
            dashboard.symbol,
            periods=indicator_periods,
        )
        if technical is not None:
            render_interpretation(technical.indicators.get('ADX'))
        st.divider()
        render_stochastic_chart(
            dashboard.symbol,
            periods=indicator_periods,
        )
        if technical is not None:
            render_interpretation(technical.indicators.get('Stochastic'))

    with tab3:
        render_configurable_target_research(dashboard.symbol, profile_name)
        st.divider()
        render_entry_quality(dashboard.symbol)
        st.divider()
        st.subheader("Profilvergleich")
        render_profile_comparison(symbol=dashboard.symbol, analysis_period="5y", max_gap_days=3)
        st.divider()
        render_buy_periods(
            symbol=dashboard.symbol,
            profile_name=profile_name,
            analysis_period="5y",
            max_gap_days=3,
        )
        st.divider()
        render_buy_period_intelligence(dashboard.symbol, profile_name)
        st.divider()
        render_historical_entry_timing(dashboard.symbol, profile_name)

    with tab4:
        st.subheader(
            "🏦 Fundamentaldaten"
        )

        fundamentals = (
            FundamentalDashboardUseCase()
            .load(
                dashboard.symbol
            )
        )

        render_fundamental_intelligence(fundamentals)
        st.divider()
        render_analyst_intelligence(dashboard.symbol, fundamentals)
        st.divider()
        render_news_intelligence(dashboard.symbol)
        st.divider()
        if fundamentals is None:
            st.warning(
                "Keine Fundamentaldaten vorhanden"
            )

        else:

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Fundamental Score",
                    f"{fundamentals.fundamental_score:.0f}/100"
                )

            with col2:
                if fundamentals.valuation == "ATTRACTIVE":
                    st.success(
                        "Attraktiv"
                    )

                elif fundamentals.valuation == "FAIR":
                    st.warning(
                        "Fair bewertet"
                    )

                else:
                    st.error(
                        "Teuer / Schwach"
                    )

            if fundamentals is None:

                st.warning(
                    "Keine Fundamentaldaten vorhanden."
                )

            else:

                st.write(
                    f"**Unternehmen:** "
                    f"{fundamentals.company_name or '-'}"
                )

                st.write(
                    f"**Sektor:** "
                    f"{fundamentals.sector or '-'}"
                )

                st.write(
                    f"**Industrie:** "
                    f"{fundamentals.industry or '-'}"
                )

                col1, col2, col3, col4 = st.columns(4)

                with col1:

                    st.metric(
                        "Market Cap",
                        (
                            f"{fundamentals.market_cap:,.0f}"
                            if fundamentals.market_cap
                            else "-"
                        )
                    )

                    st.metric(
                        "Trailing P/E",
                        (
                            f"{fundamentals.trailing_pe:.2f}"
                            if fundamentals.trailing_pe
                            else "-"
                        )
                    )

                with col2:

                    st.metric(
                        "Forward P/E",
                        (
                            f"{fundamentals.forward_pe:.2f}"
                            if fundamentals.forward_pe
                            else "-"
                        )
                    )

                    st.metric(
                        "Profit Margin",
                        (
                            f"{fundamentals.profit_margins:.1%}"
                            if fundamentals.profit_margins
                            else "-"
                        )
                    )

                with col3:

                    st.metric(
                        "Revenue Growth",
                        (
                            f"{fundamentals.revenue_growth:.1%}"
                            if fundamentals.revenue_growth
                            else "-"
                        )
                    )

                    st.metric(
                        "Target Mean Price",
                        (
                            f"{fundamentals.target_mean_price:.2f}"
                            if fundamentals.target_mean_price
                            else "-"
                        )
                    )

                with col4:
                    st.metric( 
                        "Current Price",
                        ( 
                            f"{fundamentals.current_price:.2f}"
                            if fundamentals.current_price 
                            else "-" 
                        )
                    )

                    st.metric(
                        "Target Upside",
                        (
                            f"{fundamentals.target_upside_pct:.1f}%"
                            if fundamentals.target_upside_pct is not None 
                            else "-"
                        ) 
                    )

    with tab5:
        st.subheader("Opportunity-Verlauf")
        render_opportunity_history(history=dashboard.history, profile_name=profile_name, symbol=dashboard.symbol)
        st.divider()
        st.subheader("Historische BUY-Perioden")
        render_buy_period_history_chart(symbol=dashboard.symbol, profile_name=profile_name, analysis_period="5y")
        st.divider()
        with st.expander("Begriffe und Methodik", expanded=False):
            render_glossary()

