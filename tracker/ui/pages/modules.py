import streamlit as st
from database import get_session
from database import crud
from ui.components import kpis

MODULE_ICONS = ["📦", "⚙️", "🏦", "📊", "🔐", "📡", "💰", "🧮", "🔄", "🌐", "📋", "🛡️"]
MODULE_COLORS = [
    "#6366f1", "#8b5cf6", "#ec4899", "#f59e0b",
    "#06b6d4", "#22c55e", "#ef4444", "#f97316", "#84cc16",
]


def render():
    db = get_session()
    try:
        _render(db)
    finally:
        db.close()


def _render(db):
    st.markdown("## 📦 Module Management")

    modules = crud.get_all_modules(db)
    mod_completion = crud.get_module_completion(db)
    comp_map = {m["module_id"]: m for m in mod_completion}

    # ── Create module ─────────────────────────────────────────────────────────
    with st.expander("➕ Create New Module", expanded=not modules):
        with st.form("create_module_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                code = st.text_input("Code (unique, e.g. CORE)", max_chars=20).strip().upper()
                name = st.text_input("Module Name", max_chars=100)
            with c2:
                icon = st.selectbox("Icon", MODULE_ICONS)
                color = st.selectbox("Color", MODULE_COLORS)
            description = st.text_area("Description", height=80)
            if st.form_submit_button("🚀 Create Module", use_container_width=True):
                if not code or not name:
                    st.error("Code and Name are required.")
                else:
                    try:
                        crud.create_module(db, code, name, description, color, icon)
                        st.success(f"Module **{code}** created!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    st.markdown("---")

    if not modules:
        st.info("No modules yet. Create your first module above.")
        return

    # ── Module cards ──────────────────────────────────────────────────────────
    st.markdown(f"**{len(modules)} module(s) configured**")

    for m in modules:
        comp = comp_map.get(m.id, {})
        pct = comp.get("pct", 0.0)
        total = comp.get("total", 0)
        done = comp.get("done", 0)
        blocked = comp.get("blocked", 0)

        with st.container():
            st.markdown(
                f"""<div style="background:linear-gradient(135deg,#1e1e2e,#2a2a3e);
                border:1px solid {m.color}30;border-left:4px solid {m.color};
                border-radius:12px;padding:16px 20px;margin:8px 0">
                <div style="display:flex;align-items:center;gap:12px">
                    <span style="font-size:1.8rem">{m.icon}</span>
                    <div style="flex:1">
                        <div style="font-size:1rem;font-weight:700;color:#f1f5f9">
                            {m.code} <span style="color:#64748b;font-weight:400;font-size:0.85rem">— {m.name}</span>
                        </div>
                        <div style="color:#94a3b8;font-size:0.8rem;margin-top:2px">{m.description or "No description"}</div>
                    </div>
                    <div style="text-align:right;min-width:120px">
                        <div style="font-size:1.6rem;font-weight:700;color:{m.color}">{pct}%</div>
                        <div style="color:#64748b;font-size:0.72rem">{done}/{total} tasks done</div>
                    </div>
                </div>
                {kpis.progress_bar(pct, m.color, 6)}
                <div style="display:flex;gap:16px;margin-top:8px;font-size:0.75rem;color:#64748b">
                    <span>✅ {done} done</span>
                    <span>⚡ {comp.get("in_progress",0)} in progress</span>
                    <span style="color:{'#ef4444' if blocked>0 else '#64748b'}">🚫 {blocked} blocked</span>
                    <span>📋 {comp.get("todo",0)} todo</span>
                </div>
                </div>""",
                unsafe_allow_html=True,
            )

            col_edit, col_del, _ = st.columns([1, 1, 5])
            with col_edit:
                if st.button("✏️ Edit", key=f"edit_mod_{m.id}", use_container_width=True):
                    st.session_state[f"editing_module_{m.id}"] = True

            with col_del:
                if st.button("🗑️ Delete", key=f"del_mod_{m.id}", use_container_width=True):
                    st.session_state[f"confirm_del_mod_{m.id}"] = True

            # Confirm delete dialog
            if st.session_state.get(f"confirm_del_mod_{m.id}"):
                kpis.alert_banner(
                    f"Delete module **{m.code}** and all its data? This is irreversible!", "error"
                )
                c_yes, c_no = st.columns(2)
                with c_yes:
                    if st.button("Yes, delete", key=f"yes_del_{m.id}", use_container_width=True):
                        crud.delete_module(db, m.id)
                        del st.session_state[f"confirm_del_mod_{m.id}"]
                        st.rerun()
                with c_no:
                    if st.button("Cancel", key=f"no_del_{m.id}", use_container_width=True):
                        del st.session_state[f"confirm_del_mod_{m.id}"]
                        st.rerun()

            # Inline edit form
            if st.session_state.get(f"editing_module_{m.id}"):
                with st.form(f"edit_mod_form_{m.id}"):
                    c1, c2 = st.columns(2)
                    with c1:
                        new_name = st.text_input("Name", value=m.name)
                        new_icon = st.selectbox("Icon", MODULE_ICONS,
                                                index=MODULE_ICONS.index(m.icon) if m.icon in MODULE_ICONS else 0)
                    with c2:
                        new_color = st.selectbox("Color", MODULE_COLORS,
                                                  index=MODULE_COLORS.index(m.color) if m.color in MODULE_COLORS else 0)
                        new_order = st.number_input("Order", value=m.order_index, step=1)
                    new_desc = st.text_area("Description", value=m.description or "")
                    c_save, c_cancel = st.columns(2)
                    with c_save:
                        if st.form_submit_button("💾 Save", use_container_width=True):
                            crud.update_module(db, m.id, name=new_name, description=new_desc,
                                               color=new_color, icon=new_icon, order_index=new_order)
                            del st.session_state[f"editing_module_{m.id}"]
                            st.rerun()
                    with c_cancel:
                        if st.form_submit_button("Cancel", use_container_width=True):
                            del st.session_state[f"editing_module_{m.id}"]
                            st.rerun()
