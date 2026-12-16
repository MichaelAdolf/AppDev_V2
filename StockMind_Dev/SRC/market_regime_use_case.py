"""Read-only market regime context; does not modify entry/exit decisions."""
from dataclasses import dataclass
from math import isfinite
from stockmind.infrastructure.history.chart_data_repository import ChartDataRepository
from stockmind.infrastructure.history.indicator_chart_data_repository import IndicatorChartDataRepository

@dataclass(frozen=True)
class MarketRegimeResult:
    symbol: str
    trading_date: str | None
    regime: str
    direction: str
    trend_strength: str
    momentum: str
    volatility: str
    explanation: str
    evidence: tuple[str, ...]


def num(value):
    try:
        n=float(value)
        return n if isfinite(n) else None
    except (TypeError,ValueError):return None

class MarketRegimeUseCase:
    def __init__(self,database_path=None):self.database_path=database_path
    def load(self,symbol):
        charts=ChartDataRepository(self.database_path).load_by_symbol(symbol)
        indicators=IndicatorChartDataRepository(self.database_path).load_by_symbol(symbol)
        return self.classify(symbol,charts,indicators)

    @staticmethod
    def classify(symbol,charts,indicators):
        charts=sorted(charts,key=lambda p:p.trading_date)
        indicators=sorted(indicators,key=lambda p:p.trading_date)
        by_date={p.trading_date:p for p in indicators}
        # Use the latest common date: never mix today's price with stale indicators.
        pairs=[(p,by_date[p.trading_date]) for p in charts if p.trading_date in by_date]
        if len(pairs)<50:
            return MarketRegimeResult(symbol.upper(),None,'UNKNOWN','Unklar','Nicht verfügbar','Nicht verfügbar','Nicht verfügbar','Mindestens 50 gemeinsame Handelstage mit Kurs- und Indikatordaten erforderlich.',())
        prices=[num(p.close_price) for p,_ in pairs]
        if any(x is None or x<=0 for x in prices[-50:]):
            return MarketRegimeResult(symbol.upper(),pairs[-1][0].trading_date,'UNKNOWN','Unklar','Nicht verfügbar','Nicht verfügbar','Nicht verfügbar','Kursdaten sind unvollständig.',())
        current,ind=pairs[-1]
        adx=num(ind.adx);plus=num(ind.plus_di);minus=num(ind.minus_di);hist=num(ind.macd_histogram)
        prev_hist=num(pairs[-2][1].macd_histogram)
        if None in (adx,plus,minus,hist):
            return MarketRegimeResult(symbol.upper(),current.trading_date,'UNKNOWN','Unklar','Nicht verfügbar','Nicht verfügbar','Nicht verfügbar','ADX, DI oder MACD fehlen. Keine belastbare Regimeklassifikation.',())
        sma20=sum(prices[-20:])/20;sma50=sum(prices[-50:])/50
        direction='Aufwärts' if prices[-1]>sma20>sma50 and plus>minus else 'Abwärts' if prices[-1]<sma20<sma50 and minus>plus else 'Uneinheitlich'
        strength='Stark' if adx>=40 else 'Ausgeprägt' if adx>=25 else 'Im Aufbau' if adx>=20 else 'Schwach'
        momentum='Positiv' if hist>0 else 'Negativ' if hist<0 else 'Neutral'
        if prev_hist is not None:
            momentum+=', zunehmend' if hist>prev_hist else ', abnehmend' if hist<prev_hist else ', stabil'
        upper=num(current.bollinger_upper);lower=num(current.bollinger_lower);middle=num(current.bollinger_middle)
        width=(upper-lower)/middle if None not in (upper,lower,middle) and middle>0 and upper>=lower else None
        volatility='Erhöht' if width is not None and width>=.15 else 'Moderat' if width is not None and width>=.07 else 'Niedrig' if width is not None else 'Nicht verfügbar'
        if adx<20:regime='RANGE_MARKET'
        elif direction=='Uneinheitlich':regime='TRANSITION'
        elif adx<25:regime='EMERGING_TREND'
        elif adx>=40:regime='LATE_TREND'
        else:regime='ESTABLISHED_TREND'
        names={'RANGE_MARKET':'Seitwärtsphase','TRANSITION':'Übergangsphase','EMERGING_TREND':'Trend im Aufbau','ESTABLISHED_TREND':'Etablierter Trend','LATE_TREND':'Sehr ausgeprägter Trend'}
        evidence=(f'ADX {adx:.1f}; +DI {plus:.1f}; −DI {minus:.1f}',f'EUR Close {prices[-1]:.2f}; SMA20 {sma20:.2f}; SMA50 {sma50:.2f}',f'MACD-Histogramm {hist:.3f}',f'Bollinger-Bandbreite: {width:.1%}' if width is not None else 'Bandbreite nicht verfügbar')
        explanation=f'{names[regime]} mit {direction.lower()} gerichteter bzw. uneinheitlicher Kursstruktur. Trendstärke: {strength.lower()}; Momentum: {momentum.lower()}. Volatilitätsumfeld: {volatility.lower()}. Dies ist eine deskriptive technische Einordnung, keine neue BUY-/SELL-Empfehlung.'
        return MarketRegimeResult(symbol.upper(),current.trading_date,regime,direction,strength,momentum,volatility,explanation,evidence)
