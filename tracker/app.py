import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from database import init_db
from ui.pages import dashboard, modules, backlog, upload, analytics

st.set_page_config(
    page_title="Asset Management Tracker",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": None,
        "Report a bug": None,
        "About": "Asset Management Project Tracker — Monolithic Modular Architecture Dashboard",
    },
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background-color: #0f0f1a;
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0f1a 0%, #1a1a2e 100%);
        border-right: 1px solid #1e293b;
    }
    .stButton > button {
        background: linear-gradient(135deg, #1e1e2e, #2a2a3e);
        color: #e2e8f0;
        border: 1px solid #334155;
        border-radius: 8px;
        font-size: 0.82rem;
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        border-color: #6366f1;
        color: #a5b4fc;
        background: linear-gradient(135deg, #1e1e2e, #1e1b4b);
    }
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        border: none;
        font-weight: 600;
        letter-spacing: 0.02em;
    }
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #4338ca, #6d28d9);
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(99,102,241,0.3);
    }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div {
        background: #1a1a2e !important;
        color: #e2e8f0 !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    .stNumberInput > div > div > input {
        background: #1a1a2e !important;
        color: #e2e8f0 !important;
        border: 1px solid #334155 !important;
    }
    .stFileUploader > div {
        background: #1a1a2e;
        border: 2px dashed #334155;
        border-radius: 12px;
    }
    .stFileUploader > div:hover {
        border-color: #6366f1;
    }
    .stExpander {
        background: #1a1a2e;
        border: 1px solid #1e293b;
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab-list"] {
        background: #0f0f1a;
        border-bottom: 1px solid #1e293b;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        color: #64748b;
        border-radius: 8px 8px 0 0;
        font-size: 0.85rem;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background: #1e1b4b !important;
        color: #a5b4fc !important;
        border-bottom: 2px solid #6366f1 !important;
    }
    .stAlert {
        border-radius: 8px;
    }
    div[data-testid="metric-container"] {
        background: #1a1a2e;
        border-radius: 10px;
        padding: 12px;
    }
    hr {
        border-color: #1e293b !important;
    }
    code {
        background: #1e293b !important;
        color: #a5b4fc !important;
        border-radius: 4px;
        padding: 2px 6px;
        font-size: 0.82em;
    }
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #0f0f1a; }
    ::-webkit-scrollbar-thumb { background: #334155; border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: #6366f1; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── DB Initialization ─────────────────────────────────────────────────────────
init_db()

# ── Sidebar Navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """<div style="text-align:center;padding:20px 0 10px">
        <div style="font-size:2.5rem">🏦</div>
        <div style="font-size:1rem;font-weight:700;color:#f1f5f9;margin-top:4px">Asset Tracker</div>
        <div style="font-size:0.7rem;color:#475569;margin-top:2px">Modular Architecture · 9 Modules</div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown("<hr>", unsafe_allow_html=True)

    nav_items = {
        "🎯 Dashboard": "dashboard",
        "📦 Modules": "modules",
        "📋 Backlog": "backlog",
        "📥 Inject Reports": "upload",
        "📊 Analytics": "analytics",
    }

    if "page" not in st.session_state:
        st.session_state["page"] = "dashboard"

    for label, key in nav_items.items():
        is_active = st.session_state["page"] == key
        btn_style = (
            "background:linear-gradient(135deg,#1e1b4b,#312e81)!important;"
            "color:#a5b4fc!important;border-color:#4f46e5!important;"
            if is_active else ""
        )
        if st.button(
            label,
            key=f"nav_{key}",
            use_container_width=True,
        ):
            st.session_state["page"] = key
            st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)

    # Quick stats in sidebar
    from database import get_session
    from database import crud as _crud
    _db = get_session()
    try:
        _kpi = _crud.get_global_completion(_db)
        _modules = _crud.get_all_modules(_db)
        _blocked = len(_crud.get_blocked_tasks(_db))
    finally:
        _db.close()

    st.markdown(
        f"""<div style="padding:0 4px">
        <div style="font-size:0.68rem;color:#475569;text-transform:uppercase;margin-bottom:8px">Quick Stats</div>
        <div style="display:flex;justify-content:space-between;font-size:0.8rem;margin:4px 0">
            <span style="color:#64748b">Global progress</span>
            <span style="color:#6366f1;font-weight:600">{_kpi}%</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:0.8rem;margin:4px 0">
            <span style="color:#64748b">Modules</span>
            <span style="color:#f1f5f9">{len(_modules)}/9</span>
        </div>
        <div style="display:flex;justify-content:space-between;font-size:0.8rem;margin:4px 0">
            <span style="color:#64748b">Blockers</span>
            <span style="color:{'#ef4444' if _blocked>0 else '#22c55e'};font-weight:{'600' if _blocked>0 else '400'}">{_blocked}</span>
        </div>
        </div>""",
        unsafe_allow_html=True,
    )

# ── Route to page ─────────────────────────────────────────────────────────────
page = st.session_state.get("page", "dashboard")

if page == "dashboard":
    dashboard.render()
elif page == "modules":
    modules.render()
elif page == "backlog":
    backlog.render()
elif page == "upload":
    upload.render()
elif page == "analytics":
    analytics.render()
