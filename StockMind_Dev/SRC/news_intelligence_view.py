import csv,io
import streamlit as st
from stockmind.application.intelligence.news_intelligence_use_case import NewsIntelligenceUseCase
from stockmind.application.intelligence.refresh_news_intelligence_use_case import RefreshNewsIntelligenceUseCase

def render(symbol):
 st.subheader('News Intelligence')
 if st.button('Nachrichten aktualisieren',key=f'news_refresh_{symbol}'):
  result=RefreshNewsIntelligenceUseCase().execute(symbol,force=True)
  if result['status']=='ERROR':st.warning(result['error'])
  else:st.success(f"{result['articles']} Nachrichten verarbeitet")
 try:info=NewsIntelligenceUseCase().load(symbol)
 except Exception as error:st.warning(f'News Cache nicht verfügbar: {error}');return
 st.metric('News Sentiment (7 Tage)',info['status'])
 st.caption(f"{info['recent_count']} aktuelle Artikel · Klassifizierung anhand von Überschriften, keine validierte Stimmungsmessung")
 if info['refresh']:
  st.caption(f"Letzter Abruf: {info['refresh'][0]} · Letzter Erfolg: {info['refresh'][1] or '–'}")
  if info['refresh'][2]:st.warning('Letzter Nachrichtenabruf fehlgeschlagen; gespeicherte Artikel bleiben erhalten.')
 articles=info['articles']
 if not articles:st.info('Noch keine gespeicherten Nachrichten. Bitte Aktualisierung auslösen.');return
 for a in articles:
  with st.container(border=True):
   st.markdown(f'**{a.title}**')
   st.caption(f'{a.publisher} · {a.published_at} · {a.topic} · {a.sentiment}')
   st.link_button('Originalartikel öffnen',a.url)
 buf=io.StringIO();writer=csv.writer(buf);writer.writerow(['Symbol','Datum','Quelle','Titel','URL','Thema','Stimmung','Abrufdatum'])
 for a in articles:writer.writerow([a.symbol,a.published_at,a.publisher,a.title,a.url,a.topic,a.sentiment,a.fetched_at])
 st.download_button('Nachrichten als CSV exportieren',buf.getvalue().encode('utf-8-sig'),file_name=f'StockMind_News_{symbol}.csv',mime='text/csv',key=f'news_export_{symbol}')
