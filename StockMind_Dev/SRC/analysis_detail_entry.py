from dataclasses import dataclass

@dataclass(frozen=True)
class AnalysisDetailEntry:

    symbol: str

    profile_name: str

    summary: str

    strengths: str

    weaknesses: str