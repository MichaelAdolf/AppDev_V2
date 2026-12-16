import sys,types,unittest
from types import SimpleNamespace as P
for name in ('stockmind.infrastructure','stockmind.infrastructure.history','stockmind.infrastructure.history.chart_data_repository','stockmind.infrastructure.history.indicator_chart_data_repository'):
    m=types.ModuleType(name);m.__path__=[];sys.modules[name]=m
sys.modules['stockmind.infrastructure.history.chart_data_repository'].ChartDataRepository=object
sys.modules['stockmind.infrastructure.history.indicator_chart_data_repository'].IndicatorChartDataRepository=object
from stockmind.application.intelligence.market_regime_use_case import MarketRegimeUseCase

def series(adx=30,up=True,missing=False):
    charts=[];inds=[]
    for i in range(60):
        date=f'2026-01-{i+1:03d}'
        close=100+i if up else 200-i
        charts.append(P(trading_date=date,close_price=close,bollinger_upper=close+5,bollinger_lower=close-5,bollinger_middle=close))
        inds.append(P(trading_date=date,adx=None if missing else adx,plus_di=30 if up else 10,minus_di=10 if up else 30,macd_histogram=1 if up else -1))
    return charts,inds
class MarketRegimeTests(unittest.TestCase):
    def test_uptrend(self):
        c,i=series();r=MarketRegimeUseCase.classify('AAPL',c,i);self.assertEqual(r.regime,'ESTABLISHED_TREND');self.assertEqual(r.direction,'Aufwärts')
    def test_downtrend(self):
        c,i=series(up=False);r=MarketRegimeUseCase.classify('AAPL',c,i);self.assertEqual(r.direction,'Abwärts')
    def test_range(self):
        c,i=series(adx=12);self.assertEqual(MarketRegimeUseCase.classify('AAPL',c,i).regime,'RANGE_MARKET')
    def test_missing(self):
        c,i=series(missing=True);self.assertEqual(MarketRegimeUseCase.classify('AAPL',c,i).regime,'UNKNOWN')
    def test_short(self):
        self.assertEqual(MarketRegimeUseCase.classify('AAPL',[],[]).regime,'UNKNOWN')
if __name__=='__main__':unittest.main()
