import streamlit as st
from database import get_session
from database import crud
from core.metrics import compute_velocity_series, compute_lead_time_histogram
from ui.components import charts, kpis


def render():
    db = get_session()
    try:
        _render(db)
    finally:
        db.close()


def _render(db):
    st.markdown("## 📊 Advanced Analytics")

    tab_velocity, tab_agents, tab_risks, tab_env = st.tabs(
        ["⚡ Velocity & Performance", "🤖 Agent Analytics", "🛡️ Risk & Blockers", "🌐 Deployment Matrix"]
    )

    # ── Tab 1: Velocity ───────────────────────────────────────────────────────
    with tab_velocity:
        st.markdown("### 📈 Report Throughput")
        days_range = st.slider("Time window (days)", 7, 90, 30, key="vel_days")
        velocity = compute_velocity_series(db, days=days_range)

        if velocity:
            total_injected = sum(v["count"] for v in velocity)
            active_days = sum(1 for v in velocity if v["count"] > 0)
            avg_per_day = round(total_injected / max(active_days, 1), 1)
            c1, c2, c3 = st.columns(3)
            with c1:
                kpis.kpi_card("Total Reports", total_injected, icon="📥", color="#6366f1")
            with c2:
                kpis.kpi_card("Active Days", active_days, icon="📅", color="#8b5cf6")
            with c3:
                kpis.kpi_card("Avg/Active Day", avg_per_day, icon="📉", color="#06b6d4")
            st.plotly_chart(charts.velocity_line_chart(velocity),
                            use_container_width=True, config={"displayModeBar": False})
        else:
            st.info("No reports injected yet.")

        st.markdown("### ⏱️ Lead Time Analysis")
        lt = compute_lead_time_histogram(db)
        if lt["values"]:
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                kpis.kpi_card("Avg Lead Time", f"{lt['avg']}h", icon="⏱️", color="#f59e0b")
            with c2:
                kpis.kpi_card("Median", f"{lt['median']}h", icon="📏", color="#6366f1")
            with c3:
                kpis.kpi_card("Min", f"{lt['min']}h", icon="⚡", color="#22c55e")
            with c4:
                kpis.kpi_card("Max", f"{lt['max']}h", icon="🐢", color="#ef4444")
            st.plotly_chart(
                charts.lead_time_histogram(lt["values"], lt["avg"], lt["median"]),
                use_container_width=True, config={"displayModeBar": False},
            )
        else:
            st.info("No completed tasks with lead time data yet.")

        st.markdown("### 🔄 Revision Rate (Refactoring)")
        revisions = crud.get_revision_rates(db)
        if revisions:
            total_tasks = len(crud.get_backlog(db))
            rev_pct = round(len(revisions) / max(total_tasks, 1) * 100, 1)
            c1, c2 = st.columns(2)
            with c1:
                kpis.kpi_card("Tasks Revised", len(revisions), icon="🔄", color="#ec4899")
            with c2:
                kpis.kpi_card("Revision Rate", f"{rev_pct}%", icon="📊", color="#f97316")
            st.plotly_chart(
                charts.revision_bar_chart(revisions),
                use_container_width=True, config={"displayModeBar": False},
            )
            with st.expander("View revision details"):
                for r in revisions:
                    task = crud.get_task_by_id(db, r["task_id"])
                    title = task.title if task else "—"
                    st.markdown(
                        f'<div style="padding:4px 0;font-size:0.82rem">'
                        f'<code>{r["task_id"]}</code> — {title} '
                        f'<span style="color:#ec4899">({r["revisions"]} versions)</span></div>',
                        unsafe_allow_html=True,
                    )
        else:
            st.info("No tasks have been revised yet.")

    # ── Tab 2: Agents ─────────────────────────────────────────────────────────
    with tab_agents:
        st.markdown("### 🤖 Agent Contribution")
        agent_data = crud.get_agent_contribution(db)
        if agent_data:
            c1, c2 = st.columns([1.2, 1])
            with c1:
                st.plotly_chart(
                    charts.agent_contribution_pie(agent_data),
                    use_container_width=True, config={"displayModeBar": False},
                )
            with c2:
                st.markdown("**Leaderboard**")
                for i, a in enumerate(agent_data):
                    medal = ["🥇", "🥈", "🥉"][i] if i < 3 else f"{i+1}."
                    st.markdown(
                        f'<div style="padding:6px 0;border-bottom:1px solid #1e293b;font-size:0.85rem">'
                        f'{medal} <b>{a["agent"]}</b>'
                        f'<span style="float:right;color:#6366f1">{a["reports"]} reports</span></div>',
                        unsafe_allow_html=True,
                    )
        else:
            st.info("No agent data yet.")

        st.markdown("### 📜 Full Report History")
        modules = crud.get_all_modules(db)
        mod_map = {m.id: m for m in modules}
        all_reports = crud.get_recent_activity(db, limit=100)
        if all_reports:
            filter_agent = st.selectbox(
                "Filter by Agent",
                ["All"] + sorted({r["agent_name"] for r in all_reports}),
                key="agent_filter",
            )
            filter_env = st.selectbox(
                "Filter by Environment",
                ["All", "dev", "staging", "prod"],
                key="agent_env_filter",
            )
            filtered = all_reports
            if filter_agent != "All":
                filtered = [r for r in filtered if r["agent_name"] == filter_agent]
            if filter_env != "All":
                filtered = [r for r in filtered if r["environment"] == filter_env]

            for r in filtered:
                mod = mod_map.get(r["module_id"])
                ts = r["injected_at"].strftime("%Y-%m-%d %H:%M") if r["injected_at"] else "—"
                st.markdown(
                    f'<div style="display:flex;align-items:center;gap:8px;padding:5px 0;'
                    f'border-bottom:1px solid #1e293b;font-size:0.8rem">'
                    f'<span style="color:#475569;min-width:130px">{ts}</span>'
                    f'<code style="min-width:100px">{r["task_id"]}</code>'
                    f'{kpis.status_badge(r["status"])}'
                    f'&nbsp;{kpis.env_badge(r["environment"])}'
                    f'<span style="color:#64748b;margin-left:auto">🤖 {r["agent_name"]}'
                    f'{" <small>v" + str(r["version"]) + "</small>" if r["version"] > 1 else ""}</span>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
        else:
            st.info("No reports yet.")

    # ── Tab 3: Risks ──────────────────────────────────────────────────────────
    with tab_risks:
        st.markdown("### 🚫 Blocked Tasks")
        blocked = crud.get_blocked_tasks(db)
        mod_data = crud.get_module_completion(db)
        mod_map2 = {m["module_id"]: m for m in mod_data}

        if not blocked:
            kpis.alert_banner("No blocked tasks. Everything is flowing! 🚀", "success")
        else:
            total_tasks = len(crud.get_backlog(db))
            block_pct = round(len(blocked) / max(total_tasks, 1) * 100, 1)
            critical_count = sum(1 for b in blocked if b["critical"])

            c1, c2, c3 = st.columns(3)
            with c1:
                kpis.kpi_card("Blocked Tasks", len(blocked), icon="🚫", color="#ef4444")
            with c2:
                kpis.kpi_card("Block Rate", f"{block_pct}%", icon="📊", color="#f97316")
            with c3:
                kpis.kpi_card("Critical (>24h)", critical_count, icon="🚨",
                               color="#ef4444" if critical_count > 0 else "#22c55e")

            st.markdown("---")
            for b in blocked:
                mod = mod_map2.get(b["module_id"], {})
                mod_code = mod.get("code", "?")
                level = "error" if b["critical"] else "warning"
                since_str = (
                    b["blocked_since"].strftime("%Y-%m-%d %H:%M")
                    if b["blocked_since"] else "unknown"
                )
                kpis.alert_banner(
                    f"**[{mod_code}] {b['task_id']}** — {b['title']} | "
                    f"Blocked since {since_str} ({b['hours_blocked']}h) | "
                    f"{kpis.criticality_badge(b['criticality'])}",
                    level,
                )

    # ── Tab 4: Deployment Matrix ──────────────────────────────────────────────
    with tab_env:
        st.markdown("### 🌐 Module × Environment Progress Matrix")
        env_matrix = crud.get_environment_matrix(db)
        if env_matrix:
            st.plotly_chart(
                charts.environment_heatmap(env_matrix),
                use_container_width=True, config={"displayModeBar": False},
            )
            st.markdown("#### Detail Table")
            cols = st.columns([2, 1, 1, 1, 1, 1, 1])
            for col, label in zip(cols, ["Module", "Dev %", "Dev Inj.", "Stg %", "Stg Inj.", "Prod %", "Prod Inj."]):
                col.markdown(
                    f"<div style='color:#64748b;font-size:0.72rem;text-transform:uppercase'>{label}</div>",
                    unsafe_allow_html=True,
                )
            for row in env_matrix:
                c0, c1, c2, c3, c4, c5, c6 = st.columns([2, 1, 1, 1, 1, 1, 1])
                c0.markdown(f"**{row['module_code']}**")
                c1.markdown(f"`{row['dev']}%`")
                c2.markdown(f"<span style='color:#64748b'>{row['dev_injected']}</span>", unsafe_allow_html=True)
                c3.markdown(f"`{row['staging']}%`")
                c4.markdown(f"<span style='color:#64748b'>{row['staging_injected']}</span>", unsafe_allow_html=True)
                c5.markdown(f"`{row['prod']}%`")
                c6.markdown(f"<span style='color:#64748b'>{row['prod_injected']}</span>", unsafe_allow_html=True)
        else:
            st.info("No deployment data available yet.")
