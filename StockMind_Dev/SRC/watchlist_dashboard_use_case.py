from stockmind.application.decision_intelligence.entry_decision_classifier import EntryDecisionClassifier
from stockmind.application.dashboard.models.watchlist_dashboard_result import WatchlistDashboardResult,WatchlistDashboardStock
from stockmind.application.strategy.fitted_profile_signal_use_case import FittedProfileSignalUseCase
from stockmind.infrastructure.history.latest_analysis_repository import LatestAnalysisRepository
from stockmind.infrastructure.watchlists.watchlist_repository import WatchlistRepository
class WatchlistDashboardUseCase:
 def load(self,profile_name):
  latest={x.symbol.upper():x for x in LatestAnalysisRepository().load_all(profile_name)};stocks=[];fitted_uc=FittedProfileSignalUseCase();classifier=EntryDecisionClassifier()
  for w in WatchlistRepository().load_all():
   x=latest.get(w.symbol.upper())
   if not x:continue
   fitted=fitted_uc.evaluate(w.symbol)
   decision=classifier.classify(x.signal,x.opportunity_score,x.confidence)
   fitted_decision=classifier.classify(fitted.signal,x.opportunity_score,x.confidence) if fitted.active else None
   stocks.append(WatchlistDashboardStock(x.symbol,w.company_name,x.opportunity_score,x.confidence,x.historical_success_rate,x.risk_level,x.signal,fitted.active,fitted.strategy_name,fitted.signal,fitted.base_profile,entry_status=decision.status,entry_reason=decision.reason,fitted_entry_status=fitted_decision.status if fitted_decision else "UNKNOWN"))
  return WatchlistDashboardResult(len(stocks),sum(x.signal=='BUY' for x in stocks),sum(x.signal=='HOLD' for x in stocks),sum(x.signal=='SELL' for x in stocks),sum(x.opportunity_score>=80 for x in stocks),stocks)
