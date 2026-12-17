TypeError: WatchlistDashboardStock.__init__() takes from 8 to 12 positional arguments but 15 were given
Traceback:

File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\streamlit_app.py", line 92, in <module>
    render_daily_report(standard_profile)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\daily_report_view.py", line 109, in render
    report = DailyReportDashboardUseCase().load(profile_name)
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\src\stockmind\application\dashboard\use_cases\daily_report_dashboard_use_case.py", line 19, in load
    watchlist = WatchlistDashboardUseCase().load(profile_name)
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\src\stockmind\application\dashboard\use_cases\watchlist_dashboard_use_case.py", line 16, in load
    stocks.append(WatchlistDashboardStock(x.symbol,w.company_name,x.opportunity_score,x.confidence,x.historical_success_rate,x.risk_level,x.signal,fitted.active,fitted.strategy_name,fitted.signal,fitted.base_profile,decision.status,decision.reason,fitted_decision.status if fitted_decision else "UNKNOWN"))
                  ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
