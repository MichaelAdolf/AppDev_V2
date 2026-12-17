"""Read-only interpretation of existing persisted entry decisions.
WATCH threshold is a provisional presentation policy, NOT a validated strategy.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class EntryDecision:
    status: str
    reason: str
    legacy_signal: str | None
    policy: str = "DEC1_PRESENTATION_V1"

class EntryDecisionClassifier:
    # Presentation-only candidate rule; validation required before production use.
    WATCH_SCORE = 60.0
    WATCH_CONFIDENCE = 0.50

    def classify(self, signal, score=None, confidence=None):
        legacy = str(signal).upper().strip() if signal is not None else None
        if legacy == "BUY":
            return EntryDecision("ENTRY_SIGNAL", "Bestehende BUY-Bedingungen erfüllt.", legacy)
        if legacy not in ("HOLD", "SELL"):
            return EntryDecision("UNKNOWN", "Kein gültiges Entry-Signal; keine Verkaufsentscheidung ableiten.", legacy)
        try:
            score = float(score)
            confidence = float(confidence)
            valid = isfinite(score) and isfinite(confidence) and 0 <= score <= 100 and 0 <= confidence <= 1
        except (TypeError, ValueError, OverflowError):
            valid = False
        if not valid:
            return EntryDecision("UNKNOWN", "Score oder Confidence fehlt beziehungsweise ist ungültig.", legacy)
        if score >= self.WATCH_SCORE and confidence >= self.WATCH_CONFIDENCE:
            return EntryDecision("WATCH", "Interessanter Kandidat nach vorläufiger Score-/Confidence-Anzeigeregel; kein Entry-Signal. Legacy-SELL ist keine Portfolio-Verkaufsentscheidung.", legacy)
        return EntryDecision("NOT_INTERESTING", "Vorläufige WATCH-Anzeigekriterien nicht erfüllt; kein Entry-Signal.", legacy)
