import streamlit as st
from database import get_session
from database import crud
from core.metrics import compute_dashboard_kpis, compute_velocity_series
from ui.components import kpis, charts


def render():
    db = get_session()
    try:
        _render(db)
    finally:
        db.close()


def _render(db):
    st.markdown("## 🎯 Executive Dashboard")

    kpi = compute_dashboard_kpis(db)
    mod_data = crud.get_module_completion(db)
    dist = crud.get_backlog_status_distribution(db)
    blocked_tasks = crud.get_blocked_tasks(db)
    env_matrix = crud.get_environment_matrix(db)
    velocity = compute_velocity_series(db, days=30)
    activity = crud.get_recent_activity(db, limit=8)

    # ── KPI row ───────────────────────────────────────────────────────────────
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        kpis.kpi_card("Global Progress", f"{kpi['global_pct']}%", icon="🚀", color="#6366f1")
    with c2:
        kpis.kpi_card("Tasks Done", kpi["done"], icon="✅", color="#22c55e")
    with c3:
        kpis.kpi_card("In Progress", kpi["in_progress"], icon="⚡", color="#3b82f6")
    with c4:
        kpis.kpi_card("Blocked", kpi["blocked"], icon="🚫",
                      color="#ef4444" if kpi["blocked"] > 0 else "#6b7280")
    with c5:
        kpis.kpi_card("Reports Today", kpi["reports_today"], icon="📥", color="#f59e0b")

    st.markdown("---")

    # ── Gauge + Donut ─────────────────────────────────────────────────────────
    col_g, col_d, col_v = st.columns([1.4, 1, 1.6])
    with col_g:
        st.plotly_chart(
            charts.gauge_chart(kpi["global_pct"], title="Overall Completion"),
            use_container_width=True, config={"displayModeBar": False},
        )
    with col_d:
        if dist:
            st.plotly_chart(
                charts.backlog_donut(dist),
                use_container_width=True, config={"displayModeBar": False},
            )
        else:
            st.info("No backlog items yet.")
    with col_v:
        st.markdown("**📈 Report Velocity (30d)**")
        if velocity:
            st.plotly_chart(
                charts.velocity_line_chart(velocity),
                use_container_width=True, config={"displayModeBar": False},
            )
        else:
            st.caption("No reports injected yet.")

    # ── Module progress ───────────────────────────────────────────────────────
    st.markdown("### 📦 Module Completion")
    if mod_data:
        for m in mod_data:
            col_name, col_bar, col_pct = st.columns([1.5, 5, 0.8])
            with col_name:
                st.markdown(f"**{m['icon']} {m['code']}**")
            with col_bar:
                st.markdown(kpis.progress_bar(m["pct"], m["color"]), unsafe_allow_html=True)
            with col_pct:
                st.markdown(f"`{m['pct']}%`")
        st.plotly_chart(
            charts.module_progress_bars(mod_data),
            use_container_width=True, config={"displayModeBar": False},
        )
    else:
        st.info("No modules yet. Create some in the **Modules** tab.")

    # ── Environment Matrix ────────────────────────────────────────────────────
    st.markdown("### 🌐 Deployment Matrix (Dev → Staging → Prod)")
    if env_matrix:
        st.plotly_chart(
            charts.environment_heatmap(env_matrix),
            use_container_width=True, config={"displayModeBar": False},
        )
    else:
        st.info("No deployment data yet.")

    # ── Blockers ──────────────────────────────────────────────────────────────
    if blocked_tasks:
        st.markdown("### 🚨 Active Blockers")
        for b in blocked_tasks:
            level = "error" if b["critical"] else "warning"
            mod = next((m for m in mod_data if m["module_id"] == b["module_id"]), None)
            mod_code = mod["code"] if mod else "?"
            kpis.alert_banner(
                f"[{mod_code}] **{b['task_id']}** — {b['title']} "
                f"| Blocked {b['hours_blocked']}h "
                f"| {b['criticality'].upper()}", level=level,
            )

    # ── Recent Activity ───────────────────────────────────────────────────────
    st.markdown("### 🕐 Recent Activity")
    if activity:
        for a in activity:
            mod = next((m for m in mod_data if m["module_id"] == a["module_id"]), None)
            mod_code = mod["code"] if mod else "?"
            ts = a["injected_at"].strftime("%m/%d %H:%M") if a["injected_at"] else "—"
            st.markdown(
                f'<div style="display:flex;align-items:center;gap:10px;padding:6px 0;'
                f'border-bottom:1px solid #1e293b;font-size:0.82rem">'
                f'<span style="color:#64748b;min-width:90px">{ts}</span>'
                f'<span style="color:#94a3b8;min-width:80px">📦 {mod_code}</span>'
                f'<span style="color:#e2e8f0;min-width:110px"><b>{a["task_id"]}</b></span>'
                f'{kpis.status_badge(a["status"])}'
                f'&nbsp;{kpis.env_badge(a["environment"])}'
                f'<span style="color:#64748b;margin-left:auto">🤖 {a["agent_name"]}'
                f'{"&nbsp;<small>v" + str(a["version"]) + "</small>" if a["version"] > 1 else ""}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
    else:
        st.caption("No reports injected yet.")
