"""Historical timing buckets. Each completed BUY period contributes at most one observation per bucket."""
from dataclasses import dataclass
from datetime import date,timedelta
from stockmind.infrastructure.history.buy_period_repository import BuyPeriodRepository
from stockmind.infrastructure.history.historical_setup_repository import HistoricalSetupRepository

BUCKETS=(('Tag 1–3',1,3),('Tag 4–7',4,7),('Tag 8–14',8,14),('Ab Tag 15',15,None))

@dataclass(frozen=True)
class TimingBucket:
    label:str
    sample_count:int
    target_hit_count:int
    target_hit_rate:float|None
    quality:str

@dataclass(frozen=True)
class HistoricalEntryTimingResult:
    buckets:tuple[TimingBucket,...]
    explanation:str

class HistoricalEntryTimingUseCase:
    def __init__(self,database_path=None):self.database_path=database_path
    def load(self,symbol,profile_name='balanced',analysis_period='5y'):
        periods=BuyPeriodRepository(self.database_path).load_by_symbol(symbol,profile_name,analysis_period)
        setups=HistoricalSetupRepository(self.database_path).load_by_symbol(symbol,profile_name,analysis_period)
        return self.evaluate(periods,setups)
    @staticmethod
    def evaluate(periods,setups):
        completed=sorted((p for p in periods if p.is_complete),key=lambda p:p.start_date)
        result=[]
        for label,lo,hi in BUCKETS:
            hits=[]
            for period in completed:
                start=date.fromisoformat(period.start_date);end=date.fromisoformat(period.end_date)
                # One distinct, completed setup per period/bucket. No reuse of the period's start outcome.
                eligible=[]
                for setup in setups:
                    when=date.fromisoformat(setup.setup_date)
                    age=(when-start).days+1
                    if start<=when<=end and age>=lo and (hi is None or age<=hi) and setup.is_complete and setup.outcome!='INCOMPLETE_WINDOW':
                        eligible.append(setup)
                if eligible:
                    selected=min(eligible,key=lambda s:s.setup_date)
                    hits.append(bool(selected.success))
            n=len(hits)
            result.append(TimingBucket(label,n,sum(hits),sum(hits)/n if n else None,'HIGH' if n>=50 else 'MEDIUM' if n>=20 else 'LOW' if n else 'NO_SAMPLE'))
        return HistoricalEntryTimingResult(tuple(result),
            'Nur vollständige historische 60-Tage-Outcomes. Pro BUY-Periode und Zeitfenster maximal ein Einstieg; Zeitfenster teilen sich teilweise dieselben Perioden. Kein unabhängiger Wahrscheinlichkeitsnachweis. Profil-/Individual-Versionen dürfen nicht gemischt werden.')
