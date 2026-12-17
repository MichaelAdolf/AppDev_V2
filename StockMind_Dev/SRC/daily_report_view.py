from stockmind.application.decision_intelligence.entry_decision_classifier import EntryDecisionClassifier
from datetime import datetime
import plotly.graph_objects as go
import streamlit as st
from components.daily_report_cards import action_card, money, percent, stock_card
from components.stockmind_theme import COLORS
from components.opportunity_selection_view import render_detail as render_opportunity_detail
from stockmind.application.dashboard.use_cases.daily_report_dashboard_use_case import DailyReportDashboardUseCase


def _status_text(refresh):
    if refresh.status == "CURRENT":
        return "Aktuell", COLORS["buy"]
    if refresh.status == "PARTIAL":
        return "Teilweise aktuell", COLORS["watch"]
    return "Kein Refresh-Status", COLORS["nodata"]


def _watchlist_map(stocks):
    if not stocks:
        st.info("Noch keine auswertbaren Watchlist-Daten vorhanden.")
        return
    colors = {"ENTRY_SIGNAL": COLORS["buy"], "WATCH": COLORS["watch"], "NOT_INTERESTING": "#263B55", "UNKNOWN": COLORS["nodata"]}
    labels = [x.symbol for x in stocks]
    parents = [""] * len(stocks)
    values = [max(float(x.opportunity_score or 0), 8.0) for x in stocks]
    marker_colors = [colors.get(EntryDecisionClassifier().classify(x.signal,x.opportunity_score,x.confidence).status, COLORS["nodata"]) for x in stocks]
    custom = [[x.company_name, EntryDecisionClassifier().classify(x.signal,x.opportunity_score,x.confidence).status, x.opportunity_score, x.confidence, x.historical_success_rate, x.risk_level] for x in stocks]
    fig = go.Figure(go.Treemap(
        labels=labels, parents=parents, values=values, marker_colors=marker_colors,
        customdata=custom, branchvalues="total",
        texttemplate="<b>%{label}</b><br>%{customdata[1]}<br>Score %{customdata[2]:.0f}",
        hovertemplate=("<b>%{customdata[0]} (%{label})</b><br>Entscheidung: %{customdata[1]}"
                       "<br>Score: %{customdata[2]:.1f}<br>Confidence: %{customdata[3]:.1%}"
                       "<br>Historische Evidenz: %{customdata[4]:.1%}<br>Risiko: %{customdata[5]}<extra></extra>"),
        tiling=dict(pad=3),
    ))
    fig.update_layout(margin=dict(l=0, r=0, t=4, b=0), height=420, paper_bgcolor=COLORS["surface"], plot_bgcolor=COLORS["surface"], font_color=COLORS["text"])
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def _portfolio_map(items, decisions):
    if not items:
        st.info("Noch keine offenen Positionen. Positionen können im Portfolio hinzugefügt werden.")
        return
    decision_by_position = {x.position_id: x.status for x in decisions}
    labels = [x.symbol for x in items]
    values = [max(float(x.market_value or 0), 1.0) for x in items]
    returns = [float(x.unrealized_return_pct or 0) for x in items]
    custom = [[x.company_name, x.market_value or 0, x.unrealized_profit or 0, x.unrealized_return_pct or 0, decision_by_position.get(x.position_id, "HOLD")] for x in items]
    fig = go.Figure(go.Treemap(
        labels=labels, parents=[""] * len(items), values=values, customdata=custom,
        marker=dict(colors=returns, colorscale=[[0, COLORS["exit"]], [.5, "#26313D"], [1, COLORS["buy"]]], cmid=0, colorbar=dict(title="P/L")),
        texttemplate="<b>%{label}</b><br>%{customdata[3]:+.1%}<br>%{customdata[4]}",
        hovertemplate=("<b>%{customdata[0]} (%{label})</b><br>Marktwert: %{customdata[1]:.2f} €"
                       "<br>P/L: %{customdata[2]:+.2f} € (%{customdata[3]:+.1%})"
                       "<br>Status: %{customdata[4]}<extra></extra>"), tiling=dict(pad=3),
    ))
    fig.update_layout(margin=dict(l=0, r=0, t=4, b=0), height=420, paper_bgcolor=COLORS["surface"], plot_bgcolor=COLORS["surface"], font_color=COLORS["text"])
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def _relevant_cards(report):
    portfolio_by_id = {x.position_id: x for x in report.portfolio_items}
    cards = []
    for decision in report.exit_decisions:
        if decision.status not in {"EXIT_REVIEW", "WATCH"}:
            continue
        item = portfolio_by_id.get(decision.position_id)
        if not item:
            continue
        priority = 200 if decision.status == "EXIT_REVIEW" else 150
        cards.append((priority, item.company_name, item.symbol, decision.status, item.entry_profile.title(), [
            ("P/L", percent(item.unrealized_return_pct, True)), ("Tag", f"{item.holding_days}/60")
        ], ", ".join(decision.reasons) or decision.action_text))
    for item in report.daily_items:
        if item.relevance_priority <= 0:
            continue
        cards.append((item.relevance_priority, item.company_name, item.symbol, EntryDecisionClassifier().classify(item.current_signal,item.current_score,item.current_confidence).status, item.profile_name.title(), [
            ("Score", f"{item.current_score:.1f}"),
            ("Δ", "–" if item.score_change is None else f"{item.score_change:+.1f}"),
            ("Hist.", percent(item.target_hit_rate)),
        ], item.relevance_status))
    cards.sort(key=lambda x: x[0], reverse=True)
    if not cards:
        st.info("Heute gibt es keine priorisierten Entry-, Watch- oder Exit-Ereignisse.")
        return
    for start in range(0, min(len(cards), 6), 3):
        cols = st.columns(3)
        for col, card in zip(cols, cards[start:start + 3]):
            _, company, symbol, decision, profile, metrics, note = card
            with col:
                stock_card(f"{company} ({symbol})", decision, profile, metrics, note)


def _daily_events(report):
    items = [x for x in report.daily_items if x.relevance_priority > 0][:10]
    if not items:
        st.info("Keine wesentlichen Veränderungen zum vorherigen Handelstag.")
        return
    for item in items:
        change = "" if item.score_change is None else f" · Score {item.score_change:+.1f}"
        st.markdown(
            f'<div class="sm-event"><b>{item.symbol}</b> · {item.relevance_status}{change}'
            f'<br><span style="color:{COLORS["muted"]}">{item.company_name} · {item.profile_name.title()}</span></div>',
            unsafe_allow_html=True,
        )


def render(profile_name: str):
    report = DailyReportDashboardUseCase().load(profile_name)
    status_label, status_color = _status_text(report.refresh)
    now = datetime.now().strftime("%d.%m.%Y · %H:%M")
    st.markdown("## Daily Report")
    st.caption(f"{now} · Profil {profile_name.title()}")
    left, right = st.columns([3, 1])
    with left:
        st.markdown(
            f"**Marktdaten:** {report.market_data_date or '–'} &nbsp;&nbsp; "
            f"**Vergleich:** {report.previous_market_date or '–'} &nbsp;&nbsp; "
            f"**Letzter Refresh:** {(report.refresh.last_success_at or '–').replace('T', ' ')}"
        )
    with right:
        st.markdown(f'<div style="text-align:right;color:{status_color};font-weight:700">● {status_label}</div>', unsafe_allow_html=True)
    if report.refresh.failed_symbols:
        st.warning("Keine aktuellen Daten für: " + ", ".join(report.refresh.failed_symbols))

    cols = st.columns(4)
    with cols[0]: action_card("Entry Opportunities", report.entry_count, "Aktien mit BUY prüfen", "BUY")
    with cols[1]: action_card("Exit Review", report.exit_review_count, "Positionen auf Verkauf prüfen", "EXIT_REVIEW")
    with cols[2]: action_card("Watch", report.watch_count, "Positionen beobachten", "WATCH")
    with cols[3]: action_card("Portfolio", money(report.market_value), f"{money(report.unrealized_profit)} · {percent(report.unrealized_return_pct, True)}", "HOLD")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="sm-section">Watchlist Opportunity Map</div>', unsafe_allow_html=True)
        st.caption("Größe: Opportunity Score · Farbe: aktuelle Entry-Entscheidung")
        _watchlist_map(report.watchlist_stocks)
        render_opportunity_detail(report.watchlist_stocks)
    with col2:
        st.markdown('<div class="sm-section">Portfolio Map</div>', unsafe_allow_html=True)
        st.caption("Größe: Marktwert · Farbe: unrealisierter P/L · Text: Exit-Status")
        _portfolio_map(report.portfolio_items, report.exit_decisions)

    st.divider()
    st.markdown('<div class="sm-section">Heute relevant</div>', unsafe_allow_html=True)
    st.caption("Maximal sechs priorisierte Entry-, Watch- und Exit-Ereignisse.")
    _relevant_cards(report)

    st.divider()
    st.markdown('<div class="sm-section">Tagesänderungen</div>', unsafe_allow_html=True)
    _daily_events(report)
