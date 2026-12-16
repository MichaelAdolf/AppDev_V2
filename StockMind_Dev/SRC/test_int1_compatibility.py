import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

from stockmind.domain.history.analysis_detail_entry import AnalysisDetailEntry
from stockmind.infrastructure.history.analysis_detail_repository import AnalysisDetailRepository
# Streamlit is normally launched with ui/ on sys.path. unittest from the
# repository root does not add this path automatically.
import sys
UI_DIR = Path(__file__).resolve().parents[1] / "ui"
if str(UI_DIR) not in sys.path:
    sys.path.insert(0, str(UI_DIR))

from components.decision_intelligence_view import _lines, _percent, _number, render


class CompatibilityTests(unittest.TestCase):
    def test_repository_custom_database_and_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "custom.db")
            repo = AnalysisDetailRepository(db)
            entry = AnalysisDetailEntry("AAPL", "individual", "Summary", "RSI|MACD", "Risk")
            repo.save(entry)
            self.assertEqual(repo.load("AAPL", "individual"), entry)
            self.assertIsNone(repo.load("NVDA", "individual"))
            with sqlite3.connect(db) as connection:
                self.assertEqual(connection.execute("SELECT count(*) FROM analysis_details").fetchone()[0], 1)

    def test_null_safe_formatting(self):
        self.assertEqual(_percent(None), "nicht verfügbar")
        self.assertEqual(_number(None), "–")
        self.assertEqual(_lines("RSI|MACD"), ["RSI", "MACD"])

    @patch("components.decision_intelligence_view.st")
    def test_partial_dashboard_does_not_crash(self, st):
        st.expander.return_value.__enter__.return_value = object()
        render(SimpleNamespace(profile_consensus="1/4 BUY", score_change=1.5,
                               previous_score=None, confidence_change=None,
                               score_components={"quality": 2.5}))
        self.assertTrue(st.info.called)
        self.assertTrue(st.caption.called)


if __name__ == "__main__":
    unittest.main()
