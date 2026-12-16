"""Read-only interpretation of persisted EUR technical indicators."""
from dataclasses import dataclass
from math import isfinite
from stockmind.infrastructure.history.indicator_chart_data_repository import IndicatorChartDataRepository
from stockmind.infrastructure.history.chart_data_repository import ChartDataRepository

@dataclass(frozen=True)
class IndicatorInterpretation:
    name: str
    value: float | None
    status: str
    explanation: str
    change: float | None = None

@dataclass(frozen=True)
class TechnicalInterpretationResult:
    symbol: str
    trading_date: str | None
    indicators: dict[str, IndicatorInterpretation]
    summary: str


def number(value):
    try:
        n=float(value)
        return n if isfinite(n) else None
    except (TypeError,ValueError):return None

def item(name,value,status,explanation,previous=None):
    value=number(value);previous=number(previous)
    return IndicatorInterpretation(name,value,status,explanation,value-previous if value is not None and previous is not None else None)

class TechnicalInterpretationUseCase:
    def __init__(self,database_path=None):self.database_path=database_path
    def load(self,symbol):
        indicators=IndicatorChartDataRepository(self.database_path).load_by_symbol(symbol)
        charts=ChartDataRepository(self.database_path).load_by_symbol(symbol)
        return self.interpret(symbol,indicators,charts)

    @staticmethod
    def interpret(symbol,indicators,charts):
        indicators=sorted(indicators,key=lambda x:x.trading_date)
        charts=sorted(charts,key=lambda x:x.trading_date)
        if not indicators:
            return TechnicalInterpretationResult(symbol.upper(),None,{},'Keine aktuellen Indikatordaten vorhanden.')
        current=indicators[-1];previous=indicators[-2] if len(indicators)>1 else None
        result={}
        r=number(current.rsi_14)
        if r is None:result['RSI']=item('RSI',None,'Keine Daten','Der RSI ist aktuell nicht verfügbar.')
        else:
            status='Überverkauft' if r<30 else 'Überkauft' if r>70 else 'Neutral'
            text=('Der RSI liegt unter 30. Eine Gegenbewegung ist möglich, aber nicht bestätigt.' if r<30 else 'Der RSI liegt über 70. Eine Überdehnung ist möglich, ohne dass unmittelbar eine Umkehr folgen muss.' if r>70 else 'Der RSI liegt im mittleren Bereich. Allein daraus entsteht kein Einstiegssignal.')
            result['RSI']=item('RSI',r,status,text,getattr(previous,'rsi_14',None))
        hist=number(current.macd_histogram);prevhist=number(getattr(previous,'macd_histogram',None))
        if hist is None:result['MACD']=item('MACD',None,'Keine Daten','MACD-Histogramm nicht verfügbar.')
        else:
            direction='verbessert sich' if prevhist is not None and hist>prevhist else 'schwächt sich ab' if prevhist is not None and hist<prevhist else 'ohne bestätigte Veränderung'
            result['MACD']=item('MACD',hist,'Positives Momentum' if hist>0 else 'Negatives Momentum' if hist<0 else 'Neutral',f'Das Histogramm ist {"positiv" if hist>0 else "negativ" if hist<0 else "neutral"} und {direction}. Ein Histogrammwechsel allein bestätigt keinen Trend.',prevhist)
        adx=number(current.adx);plus=number(current.plus_di);minus=number(current.minus_di)
        if adx is None:result['ADX']=item('ADX',None,'Keine Daten','Trendstärke nicht verfügbar.')
        else:
            trend='Aufwärtsrichtung' if plus is not None and minus is not None and plus>minus else 'Abwärtsrichtung' if plus is not None and minus is not None and minus>plus else 'Richtung unklar'
            status='Starker Trend' if adx>=25 else 'Schwacher/unklarer Trend' if adx<20 else 'Trend im Aufbau'
            result['ADX']=item('ADX',adx,status,f'ADX bewertet die Trendstärke, nicht die Richtung. +DI/−DI deuten auf {trend} hin.',getattr(previous,'adx',None))
        k=number(current.stoch_k);d=number(current.stoch_d)
        if k is None:result['Stochastic']=item('Stochastic',None,'Keine Daten','Stochastic ist nicht verfügbar.')
        else:
            status='Überverkauft' if k<20 else 'Überkauft' if k>80 else 'Neutral'
            relative='oberhalb' if d is not None and k>d else 'unterhalb' if d is not None and k<d else 'auf Höhe' if d is not None else 'ohne Vergleich zur Signallinie'
            result['Stochastic']=item('Stochastic',k,status,f'%K liegt {relative} von %D. Kurzfristiges Timing-Signal, keine eigenständige Kaufempfehlung.',getattr(previous,'stoch_k',None))
        chart=charts[-1] if charts else None
        close=number(getattr(chart,'close_price',None));lower=number(getattr(chart,'bollinger_lower',None));upper=number(getattr(chart,'bollinger_upper',None))
        if close is None or lower is None or upper is None or upper<=lower:result['Bollinger']=item('Bollinger',None,'Keine Daten','Kurs oder Bandgrenzen fehlen.')
        else:
            pos=(close-lower)/(upper-lower)
            status='Unter unterem Band' if pos<0 else 'Über oberem Band' if pos>1 else 'Nahe unterem Band' if pos<=.2 else 'Nahe oberem Band' if pos>=.8 else 'Innerhalb der Bänder'
            result['Bollinger']=item('Bollinger',pos,status,'Die Bandposition beschreibt die relative Kurslage und mögliche Überdehnung, nicht die Wahrscheinlichkeit einer Gegenbewegung.')
        closes=[number(x.close_price) for x in charts]
        closes=[x for x in closes if x is not None]
        if len(closes)<50:result['Moving Averages']=item('Moving Averages',None,'Zu wenig Daten','Für SMA20/SMA50 werden mindestens 50 gültige Schlusskurse benötigt.')
        else:
            sma20=sum(closes[-20:])/20;sma50=sum(closes[-50:])/50
            status='Aufwärtstendenz' if closes[-1]>sma20>sma50 else 'Abwärtstendenz' if closes[-1]<sma20<sma50 else 'Gemischtes Trendbild'
            result['Moving Averages']=item('Moving Averages',closes[-1],status,f'EUR-Kurs {closes[-1]:.2f}, SMA20 {sma20:.2f}, SMA50 {sma50:.2f}. Die gleitenden Durchschnitte beschreiben den Trend, nicht das Entry-Signal.')
        positives=sum(result[k].status in ('Positives Momentum','Aufwärtstendenz') for k in ('MACD','Moving Averages'))
        negatives=sum(result[k].status in ('Negatives Momentum','Abwärtstendenz') for k in ('MACD','Moving Averages'))
        overall='Eher positives technisches Bild.' if positives==2 else 'Eher negatives technisches Bild.' if negatives==2 else 'Gemischtes technisches Bild.'
        summary=overall+' Die Indikatoren liefern Kontext, keine zusätzliche BUY/HOLD-Entscheidung. Widersprüche und Trendrisiken bleiben zu beachten.'
        return TechnicalInterpretationResult(symbol.upper(),current.trading_date,result,summary)
