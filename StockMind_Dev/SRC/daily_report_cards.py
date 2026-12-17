from html import escape
import streamlit as st
from components.stockmind_theme import COLORS

STATUS_COLORS = {
    "BUY": COLORS["buy"], "HOLD": COLORS["hold"], "WATCH": COLORS["watch"],
    "EXIT_REVIEW": COLORS["exit"], "SELL": COLORS["exit"], "NO_DATA": COLORS["nodata"],
}


def money(value):
    value = float(value or 0.0)
    raw = f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{raw} €"


def percent(value, signed=False):
    if value is None:
        return "–"
    return f"{value:+.1%}" if signed else f"{value:.1%}"


def action_card(title, value, detail, status):
    color = STATUS_COLORS.get(status, COLORS["nodata"])
    st.markdown(
        f"""<div class="sm-card" style="border-top:3px solid {color}">
        <div class="sm-kicker">{escape(title)}</div>
        <div class="sm-value">{escape(str(value))}</div>
        <div class="sm-detail">{escape(detail)}</div></div>""",
        unsafe_allow_html=True,
    )


def stock_card(title, decision, profile, metrics, note=None):
    color = STATUS_COLORS.get(decision, COLORS["nodata"])
    rows = "".join(
        f'<span style="color:{COLORS["muted"]}">{escape(str(k))}</span> '
        f'<b style="color:{COLORS["text"]}">{escape(str(v))}</b>&nbsp;&nbsp;'
        for k, v in metrics
    )
    st.markdown(
        f"""<div class="sm-card" style="border-left:4px solid {color}">
        <div class="sm-kicker">{escape(profile)}</div>
        <div class="sm-title">{escape(title)}</div>
        <span class="sm-status" style="color:{color};background:{color}20">{escape(decision.replace("_", " "))}</span>
        <div class="sm-detail">{rows}</div>
        {f'<div class="sm-detail">{escape(note)}</div>' if note else ''}</div>""",
        unsafe_allow_html=True,
    )
