from stockmind.application.decision_intelligence.entry_decision_classifier import EntryDecisionClassifier
"""Read-only explanation of persisted StockMind decision results.

This view deliberately does not recalculate or modify entry decisions.
"""
import math
import streamlit as st


def _percent(value):
    try:
        number = float(value)
        return f"{number:.1%}" if math.isfinite(number) else "nicht verfügbar"
    except (TypeError, ValueError):
        return "nicht verfügbar"


def _number(value, signed=False):
    try:
        number = float(value)
        if not math.isfinite(number):
            return "–"
        return f"{number:+.1f}" if signed else f"{number:.1f}"
    except (TypeError, ValueError):
        return "–"


def _lines(values):
    if values is None:
        return []
    if isinstance(values, str):
        return [part.strip() for part in values.split("|") if part.strip()]
    return [str(value) for value in values if value is not None]


def render(dashboard):
    st.subheader("Decision Intelligence")
    consensus = getattr(dashboard, "profile_consensus", None)
    st.info(consensus or "Noch kein Profilkonsens verfügbar.")

    with st.expander("Warum diese Einschätzung?", expanded=False):
        st.write("**Erfüllte Kriterien**")
        strengths = _lines(getattr(dashboard, "strengths", None))
        if strengths:
            for strength in strengths:
                st.write(f"✓ {strength}")
        else:
            st.caption("Keine erfüllten Kriterien dokumentiert.")

        st.write("**Historische Evidenz:** " +
                 f"{_percent(getattr(dashboard, 'period_target_hit_rate', None))} aus " +
                 f"{getattr(dashboard, 'complete_buy_period_count', 0) or 0} vollständigen Perioden")
        st.write("**Confidence:** " + _percent(getattr(dashboard, "confidence", None)) +
                 " | **Risiko:** " + str(getattr(dashboard, "risk_level", None) or "nicht verfügbar"))

        st.write("**Score-Komponenten**")
        components = getattr(dashboard, "score_components", None) or {}
        for key, label in (("quality", "Quality"), ("confidence", "Confidence"),
                           ("historical", "Historische Evidenz"), ("risk", "Risiko")):
            st.write(f"{label}: {_number(components.get(key), signed=True)}")

    change = getattr(dashboard, "score_change", None)
    if change is not None:
        st.caption(
            "Vorheriger Handelstag: Score " + _number(getattr(dashboard, "previous_score", None)) +
            " → " + _number(getattr(dashboard, "score", None)) +
            " (" + _number(change, signed=True) + ") | Signal " +
            EntryDecisionClassifier().classify(getattr(dashboard, "previous_signal", None),getattr(dashboard, "previous_score", None),getattr(dashboard, "previous_confidence", None)).status + " → " +
            str(getattr(dashboard, "entry_status", "UNKNOWN")) + " | Confidence Δ " +
            _percent(getattr(dashboard, "confidence_change", None)) + " | Risiko " +
            str(getattr(dashboard, "previous_risk", None) or "–") + " → " +
            str(getattr(dashboard, "risk_level", None) or "–")
        )
