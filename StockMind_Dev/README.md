(.venv) PS D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform> python -m unittest tests.test_int1_compatibility                                            
..E                                                                                          
======================================================================
ERROR: test_repository_custom_database_and_roundtrip (tests.test_int1_compatibility.CompatibilityTests.test_repository_custom_database_and_roundtrip)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\shutil.py", line 625, in _rmtree_unsafe
    os.unlink(fullname)
    ~~~~~~~~~^^^^^^^^^^
PermissionError: [WinError 32] Der Prozess kann nicht auf die Datei zugreifen, da sie von einem anderen Prozess verwendet wird: 'C:\\Users\\Michael\\AppData\\Local\\Temp\\tmp2imvrl16\\custom.db'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\tests\test_int1_compatibility.py", line 22, in test_repository_custom_database_and_roundtrip
    with tempfile.TemporaryDirectory() as tmp:
         ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\tempfile.py", line 951, in __exit__
    self.cleanup()
    ~~~~~~~~~~~~^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\tempfile.py", line 955, in cleanup
    self._rmtree(self.name, ignore_errors=self._ignore_cleanup_errors)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\tempfile.py", line 935, in _rmtree
    _shutil.rmtree(name, onexc=onexc)
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\shutil.py", line 790, in rmtree
    return _rmtree_unsafe(path, onexc)
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\shutil.py", line 629, in _rmtree_unsafe
    onexc(os.unlink, fullname, err)
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\tempfile.py", line 910, in onexc
    _os.unlink(path)
    ~~~~~~~~~~^^^^^^
PermissionError: [WinError 32] Der Prozess kann nicht auf die Datei zugreifen, da sie von einem anderen Prozess verwendet wird: 'C:\\Users\\Michael\\AppData\\Local\\Temp\\tmp2imvrl16\\custom.db'

----------------------------------------------------------------------
Ran 3 tests in 0.031s

FAILED (errors=1)


Und in Streamlit bekomme ich folgenden Fehler:
AttributeError: 'AnalysisHistoryEntry' object has no attribute 'trading_date'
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
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\stock_detail_view.py", line 220, in render
    render_opportunity_history(
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^
        history=dashboard.history,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
        profile_name=profile_name,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
        symbol=dashboard.symbol,
        ^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\opportunity_history_view.py", line 20, in render
    "Datum": item.trading_date,
             ^^^^^^^^^^^^^^^^^
