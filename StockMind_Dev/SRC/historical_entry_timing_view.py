import streamlit as st
from stockmind.application.intelligence.historical_entry_timing_use_case import HistoricalEntryTimingUseCase

def render(symbol,profile_name):
    st.subheader('Historical Entry Timing')
    try:r=HistoricalEntryTimingUseCase().load(symbol,profile_name)
    except Exception as error:st.warning(f'Historische Timing-Auswertung nicht verfügbar: {error}');return
    st.dataframe([{'Einstiegstag':b.label,'Vollständige Fälle':b.sample_count,'+8 % erreicht':b.target_hit_count,'Trefferquote':f'{b.target_hit_rate:.1%}' if b.target_hit_rate is not None else '–','Stichprobe':b.quality} for b in r.buckets],hide_index=True,width='stretch')
    st.caption(r.explanation)
