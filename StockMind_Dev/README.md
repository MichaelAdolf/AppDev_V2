streamlit.errors.StreamlitAPIException: st.session_state.individual_training_symbol cannot be modified after the widget with key individual_training_symbol is instantiated.
Traceback:

File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\streamlit_app.py", line 112, in <module>
    render_entry_strategy()
    ~~~~~~~~~~~~~~~~~~~~~^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\strategy_center_view.py", line 9, in render_entry
    render_entry_research()
    ~~~~~~~~~~~~~~~~~~~~~^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\ui\components\entry_strategy_research_view.py", line 24, in render
    st.session_state['individual_training_result']=result;st.session_state['individual_training_symbol']=labels[label];st.session_state['confirm_individual_proposal']=False
                                                          ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\.venv\Lib\site-packages\streamlit\runtime\metrics_util.py", line 596, in wrapped_func
    result = non_optional_func(*args, **kwargs)
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\.venv\Lib\site-packages\streamlit\runtime\state\session_state_proxy.py", line 114, in __setitem__
    get_session_state()[key] = value
    ~~~~~~~~~~~~~~~~~~~^^^^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\.venv\Lib\site-packages\streamlit\runtime\state\safe_session_state.py", line 109, in __setitem__
    self._state[key] = value
    ~~~~~~~~~~~^^^^^
File "D:\Users\Michael\Dokumente\16_AppDev\stockmind-platform\.venv\Lib\site-packages\streamlit\runtime\state\session_state.py", line 800, in __setitem__
    raise StreamlitAPIException(
    ...<2 lines>...
    )
