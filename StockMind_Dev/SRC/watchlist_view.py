import pandas as pd
import streamlit as st
from components.decision_ui import label,render_card
from stockmind.application.dashboard.use_cases.watchlist_dashboard_use_case import WatchlistDashboardUseCase
from stockmind.application.dashboard.use_cases.alerts_dashboard_use_case import AlertsDashboardUseCase
from stockmind.application.dashboard.use_cases.watchlist_profile_matrix_use_case import WatchlistProfileMatrixUseCase
from components.opportunity_selection_view import request_stock

def render_alert(alert):
 message=f'**{alert.title}: {alert.symbol}**  {alert.message}  Profil: `{alert.profile_name}` | Auslöser: {alert.reason}'
 {'success':st.success,'warning':st.warning,'error':st.error}.get(alert.severity,st.info)(message)
def render(profile_name):
 dashboard=WatchlistDashboardUseCase().load(profile_name);results=sorted(dashboard.stocks,key=lambda x:x.opportunity_score,reverse=True)
 st.subheader('Watchlist Entry-Entscheidungen');st.caption(f'Ausgewähltes Profil: {profile_name.title()}. Entscheidung zuerst, Kennzahlen als Begründung.')
 c1,c2,c3,c4=st.columns(4);c1.metric('Aktien',dashboard.stock_count);c2.metric('🟢 ENTRY SIGNAL',sum(x.entry_status=='ENTRY_SIGNAL' for x in results));c3.metric('🔵 WATCH',sum(x.entry_status=='WATCH' for x in results));c4.metric('⚪ NOT INTERESTING',sum(x.entry_status=='NOT_INTERESTING' for x in results))
 unknown=sum(x.entry_status=='UNKNOWN' for x in results)
 if unknown:st.warning(f'{unknown} Aktien ohne gültige Entry-Einstufung (UNKNOWN). Bitte Datenqualität prüfen.')
 buys=[x for x in results if x.entry_status=='ENTRY_SIGNAL']
 if buys:
  st.subheader('Heute Einstieg prüfen')
  for item in buys[:5]:
   render_card('ENTRY_SIGNAL',f'{item.company_name} ({item.symbol})',[('Score',f'{item.opportunity_score:.1f}'),('Confidence',f'{item.confidence:.1%}'),('Hist. Evidenz',f'{item.historical_success_rate:.1%}'),('Risiko',item.risk_level)],f'Profil: {profile_name.title()}')
 st.subheader('Gesamte Watchlist · Profilentscheidungen')
 mode=st.radio('Ansicht',['Kompakt','Erweitert'],horizontal=True,key='ui13_watchlist_mode')
 sort=st.selectbox('Sortierung',['Unternehmen A–Z','Opportunity Score','Confidence','Hist. Evidenz','Entry-Status','Risiko'],key='ui13_watchlist_sort')
 rows=WatchlistProfileMatrixUseCase().load(profile_name)
 if rows:
  df=pd.DataFrame(rows)
  column={'Unternehmen A–Z':'Unternehmen','Opportunity Score':'Opportunity Score','Confidence':'Confidence %','Hist. Evidenz':'Hist. Evidenz %','Entry-Status':'Entry-Status','Risiko':'Risiko'}[sort]
  df=df.sort_values(column,ascending=sort in ('Unternehmen A–Z','Risiko'),na_position='last',kind='stable')
  cols=['Unternehmen','Symbol','Conservative','Balanced','Aggressive','Individual','Opportunity Score','Confidence %']
  if mode=='Erweitert':cols+=['Hist. Evidenz %','Risiko','Entry-Status']
  st.dataframe(df[cols],hide_index=True,width='stretch')
  symbols=df['Symbol'].tolist()
  symbol=st.selectbox('Aktie für Detailanalyse',symbols,key='ui13_watchlist_symbol')
  if st.button('🔎 Für Aktienanalyse übernehmen',key='ui13_watchlist_open'):
   request_stock(symbol)
   st.success('Aktie vorgemerkt. Bitte oben den Tab Aktienanalyse öffnen.')
 else:st.info('Keine aktiven Watchlist-Einträge vorhanden.')
 st.divider();st.subheader('Alerts');alerts=AlertsDashboardUseCase().load(profile_name)
 if alerts:
  for alert in alerts[:10]:render_alert(alert)
 else:st.success('Keine besonderen Alerts vorhanden.')
