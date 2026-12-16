TypeError: StockDetailDashboardResult.__init__() missing 15 required positional arguments: 'period_statistics', 'active_period_phase', 'profile_consensus', 'profile_buy_count', 'score_components', 'previous_score', 'score_change', 'previous_signal', 'previous_confidence', 'confidence_change', 'previous_risk', 'calibration', 'fundamental', 'analyst_target_difference_pct', and 'data_status'
Traceback:

File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\streamlit_app.py", line 106, in <module>
    render_stock_detail(
    ~~~~~~~~~~~~~~~~~~~^
        profile_name=standard_profile,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        symbol=selected_symbol,
        ^^^^^^^^^^^^^^^^^^^^^^^
        decision_renderer=lambda: render_stock_decision_summary(selected_symbol, profile),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\stock_detail_view.py", line 59, in render
    .load(
     ~~~~^
        profile_name=profile_name,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
        symbol=symbol
        ^^^^^^^^^^^^^
    )
    ^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\src\stockmind\application\dashboard\use_cases\stock_detail_dashboard_use_case.py", line 53, in load
    return StockDetailDashboardResult(
        symbol=stock.symbol,
    ...<37 lines>...
        period_negative_rate=stats.negative_rate,
    )
