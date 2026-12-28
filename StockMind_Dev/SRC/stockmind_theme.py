import streamlit as st

COLORS = {
    "background": "#0B0F14",
    "surface": "#141A22",
    "surface_2": "#1A212B",
    "border": "#27313D",
    "text": "#F5F7FA",
    "muted": "#98A5B5",
    "buy": "#16C784",
    "hold": "#3B82F6",
    "watch": "#F5B942",
    "exit": "#EA3943",
    "nodata": "#687484",
    "cyan": "#4CC9F0",
    "violet": "#8B5CF6",
}


def apply_stockmind_theme():
    st.markdown(
        f"""
        <style>
        .stApp {{ background: {COLORS['background']}; }}
        [data-testid="stHeader"] {{ background: rgba(11,15,20,.82); }}
        [data-testid="stSidebar"] {{ background: #0E131A; }}
        div[data-testid="stMetric"] {{
            background: linear-gradient(145deg,{COLORS['surface']},{COLORS['surface_2']});
            border: 1px solid {COLORS['border']}; border-radius: 16px;
            padding: 14px 16px; box-shadow: 0 8px 26px rgba(0,0,0,.18);
        }}
          .st-key-ui141_overview div[data-testid="stMetric"] {{
              min-height: 138px; height: 100%; box-sizing: border-box;
              display: flex; flex-direction: column; justify-content: flex-start;
          }}
          .st-key-ui141_overview div[data-testid="stMetricDelta"] {{ min-height: 22px; }}
          .st-key-ui141_overview div[data-testid="stMetricValue"] {{ overflow-wrap: anywhere; }}
        div[data-testid="stMetricLabel"] {{ color: {COLORS['muted']}; }}
        div[data-testid="stMetricValue"] {{ color: {COLORS['text']}; }}
        .sm-card {{
            background: linear-gradient(145deg,{COLORS['surface']},{COLORS['surface_2']});
            border: 1px solid {COLORS['border']}; border-radius: 18px;
            padding: 18px; min-height: 132px; box-shadow: 0 10px 28px rgba(0,0,0,.20);
        }}
        .sm-kicker {{ color:{COLORS['muted']}; font-size:.78rem; text-transform:uppercase; letter-spacing:.08em; }}
        .sm-title {{ color:{COLORS['text']}; font-size:1.04rem; font-weight:700; margin:.25rem 0; }}
        .sm-value {{ color:{COLORS['text']}; font-size:1.9rem; font-weight:750; line-height:1.05; }}
        .sm-detail {{ color:{COLORS['muted']}; font-size:.88rem; margin-top:.45rem; }}
        .sm-status {{ display:inline-block; padding:.24rem .55rem; border-radius:999px; font-size:.75rem; font-weight:700; }}
        .sm-section {{ font-size:1.2rem; font-weight:700; margin-top:.8rem; color:{COLORS['text']}; }}
        .sm-event {{ border-left:3px solid {COLORS['cyan']}; padding:.5rem .85rem; margin:.35rem 0; background:{COLORS['surface']}; border-radius:0 10px 10px 0; }}
        .js-plotly-plot, .plot-container {{ border-radius:16px; overflow:hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
