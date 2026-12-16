TypeError: 'NoneType' object is not subscriptable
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
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\stock_detail_view.py", line 133, in render
    render_decision_intelligence(dashboard)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\decision_intelligence_view.py", line 9, in render
    for key,label in (("quality","Quality"),("confidence","Confidence"),("historical","Historische Evidenz"),("risk","Risiko")):st.write(f"{label}: {dashboard.score_components[key]:+.1f}")
