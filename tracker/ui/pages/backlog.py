import streamlit as st
from database import get_session
from database import crud
from ui.components import kpis

CRITICALITIES = ["low", "medium", "high", "critical"]
STATUSES = ["todo", "in_progress", "blocked", "completed", "cancelled"]


def render():
    db = get_session()
    try:
        _render(db)
    finally:
        db.close()


def _render(db):
    st.markdown("## 📋 Backlog Management")

    modules = crud.get_all_modules(db)
    if not modules:
        kpis.alert_banner("Create at least one module before adding backlog items.", "info")
        return

    module_map = {m.id: m for m in modules}
    module_options = {f"{m.icon} {m.code} — {m.name}": m.id for m in modules}

    # ── Add item ──────────────────────────────────────────────────────────────
    with st.expander("➕ Add Backlog Item", expanded=False):
        with st.form("add_task_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                sel_module = st.selectbox("Module", list(module_options.keys()))
                task_id = st.text_input("Task ID (e.g. CORE-001)").strip().upper()
            with c2:
                criticality = st.selectbox("Criticality", CRITICALITIES, index=1)
                milestone = st.text_input("Milestone (optional)")
            title = st.text_input("Title", max_chars=200)
            description = st.text_area("Description", height=80)
            estimated_hours = st.number_input("Estimated Hours", min_value=0.0, step=0.5)
            if st.form_submit_button("📥 Add to Backlog", use_container_width=True):
                if not task_id or not title:
                    st.error("Task ID and Title are required.")
                else:
                    try:
                        crud.create_backlog_item(
                            db, module_options[sel_module], task_id, title,
                            description, criticality, milestone, estimated_hours,
                        )
                        st.success(f"Task **{task_id}** added.")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    st.markdown("---")

    # ── Filters ───────────────────────────────────────────────────────────────
    with st.container():
        fc1, fc2, fc3, fc4 = st.columns([2, 1.5, 1.5, 1])
        with fc1:
            filter_module = st.selectbox(
                "Filter by Module",
                ["All"] + [f"{m.icon} {m.code}" for m in modules],
                key="bl_filter_mod",
            )
        with fc2:
            filter_status = st.selectbox("Status", ["All"] + STATUSES, key="bl_filter_status")
        with fc3:
            filter_crit = st.selectbox("Criticality", ["All"] + CRITICALITIES, key="bl_filter_crit")
        with fc4:
            filter_text = st.text_input("Search", placeholder="task id / title", key="bl_search")

    sel_mod_id = None
    if filter_module != "All":
        code = filter_module.split(" ", 1)[-1].split(" ")[0]
        mod = crud.get_module_by_code(db, code)
        if mod:
            sel_mod_id = mod.id

    items = crud.get_backlog(db, module_id=sel_mod_id,
                             status=None if filter_status == "All" else filter_status)

    if filter_crit != "All":
        items = [i for i in items if i.criticality == filter_crit]
    if filter_text:
        q = filter_text.lower()
        items = [i for i in items if q in i.task_id.lower() or q in i.title.lower()]

    st.markdown(f"**{len(items)} item(s)**")

    if not items:
        st.info("No backlog items match your filters.")
        return

    # ── Table header ──────────────────────────────────────────────────────────
    hc1, hc2, hc3, hc4, hc5, hc6 = st.columns([1.2, 1, 3, 1, 1, 1.2])
    for col, label in zip(
        [hc1, hc2, hc3, hc4, hc5, hc6],
        ["Module", "Task ID", "Title", "Criticality", "Status", "Actions"],
    ):
        col.markdown(f"<div style='color:#64748b;font-size:0.72rem;text-transform:uppercase'>{label}</div>",
                     unsafe_allow_html=True)

    st.markdown("<hr style='border-color:#1e293b;margin:4px 0'>", unsafe_allow_html=True)

    for item in items:
        mod = module_map.get(item.module_id)
        c1, c2, c3, c4, c5, c6 = st.columns([1.2, 1, 3, 1, 1, 1.2])
        with c1:
            if mod:
                st.markdown(
                    f"<span style='color:{mod.color};font-weight:600'>{mod.icon} {mod.code}</span>",
                    unsafe_allow_html=True,
                )
        with c2:
            st.markdown(f"<code style='font-size:0.78rem'>{item.task_id}</code>", unsafe_allow_html=True)
        with c3:
            st.markdown(f"<span style='font-size:0.85rem'>{item.title}</span>", unsafe_allow_html=True)
        with c4:
            st.markdown(kpis.criticality_badge(item.criticality), unsafe_allow_html=True)
        with c5:
            st.markdown(kpis.status_badge(item.current_status), unsafe_allow_html=True)
        with c6:
            col_e, col_d = st.columns(2)
            with col_e:
                if st.button("✏️", key=f"e_{item.task_id}", help="Edit"):
                    st.session_state[f"edit_task_{item.task_id}"] = True
            with col_d:
                if st.button("🗑️", key=f"d_{item.task_id}", help="Delete"):
                    st.session_state[f"del_task_{item.task_id}"] = True

        # Inline delete confirm
        if st.session_state.get(f"del_task_{item.task_id}"):
            st.warning(f"Delete task **{item.task_id}**?")
            cy, cn = st.columns(2)
            with cy:
                if st.button("Yes, delete", key=f"yd_{item.task_id}"):
                    crud.delete_backlog_item(db, item.task_id)
                    del st.session_state[f"del_task_{item.task_id}"]
                    st.rerun()
            with cn:
                if st.button("Cancel", key=f"nd_{item.task_id}"):
                    del st.session_state[f"del_task_{item.task_id}"]
                    st.rerun()

        # Inline edit form
        if st.session_state.get(f"edit_task_{item.task_id}"):
            with st.form(f"edit_task_form_{item.task_id}"):
                ec1, ec2 = st.columns(2)
                with ec1:
                    new_title = st.text_input("Title", value=item.title)
                    new_crit = st.selectbox("Criticality", CRITICALITIES,
                                            index=CRITICALITIES.index(item.criticality))
                with ec2:
                    new_milestone = st.text_input("Milestone", value=item.milestone or "")
                    new_hours = st.number_input("Est. Hours", value=item.estimated_hours or 0.0, step=0.5)
                new_desc = st.text_area("Description", value=item.description or "")
                fs, fc2 = st.columns(2)
                with fs:
                    if st.form_submit_button("💾 Save"):
                        crud.update_backlog_item(
                            db, item.task_id, title=new_title, description=new_desc,
                            criticality=new_crit, milestone=new_milestone, estimated_hours=new_hours,
                        )
                        del st.session_state[f"edit_task_{item.task_id}"]
                        st.rerun()
                with fc2:
                    if st.form_submit_button("Cancel"):
                        del st.session_state[f"edit_task_{item.task_id}"]
                        st.rerun()

        st.markdown("<hr style='border-color:#1e293b;margin:2px 0'>", unsafe_allow_html=True)

    # ── Milestone management ──────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 🏁 Milestones")
    with st.expander("Add Milestone"):
        with st.form("add_milestone_form", clear_on_submit=True):
            mc1, mc2 = st.columns(2)
            with mc1:
                ms_module = st.selectbox("Module", list(module_options.keys()), key="ms_mod")
                ms_name = st.text_input("Milestone Name")
            with mc2:
                ms_date = st.date_input("Target Date")
            ms_desc = st.text_area("Description", height=60)
            if st.form_submit_button("Add Milestone"):
                from datetime import datetime
                if ms_name:
                    crud.create_milestone(
                        db, module_options[ms_module], ms_name, ms_desc,
                        datetime.combine(ms_date, datetime.min.time()) if ms_date else None,
                    )
                    st.success("Milestone added.")
                    st.rerun()

    milestones = crud.get_milestones(db, module_id=sel_mod_id)
    for ms in milestones:
        mod = module_map.get(ms.module_id)
        icon = "✅" if ms.completed else ("⏰" if ms.target_date else "🏁")
        date_str = ms.target_date.strftime("%Y-%m-%d") if ms.target_date else "No date"
        st.markdown(
            f'<div style="padding:6px 12px;border-left:3px solid '
            f'{"#22c55e" if ms.completed else "#6366f1"};'
            f'margin:4px 0;font-size:0.85rem">'
            f'{icon} <b>{ms.name}</b> '
            f'<span style="color:#64748b">| {mod.code if mod else "?"} | {date_str}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
