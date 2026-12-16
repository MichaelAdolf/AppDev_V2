.venv) PS D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform> python -m unittest tests.test_int1_compatibility
>> 
E
======================================================================
ERROR: test_int1_compatibility (unittest.loader._FailedTest.test_int1_compatibility)
----------------------------------------------------------------------
ImportError: Failed to import test module: test_int1_compatibility
Traceback (most recent call last):
  File "C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0\Lib\unittest\loader.py", line 137, in loadTestsFromName
    module = __import__(module_name)
  File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\tests\test_int1_compatibility.py", line 10, in <module>
    from components.decision_intelligence_view import _lines, _percent, _number, render
ModuleNotFoundError: No module named 'components'


----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (errors=1)
