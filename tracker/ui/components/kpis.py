import streamlit as st


def kpi_card(label: str, value, delta=None, delta_label: str = "",
             color: str = "#6366f1", icon: str = "📊"):
    delta_html = ""
    if delta is not None:
        sign = "▲" if delta >= 0 else "▼"
        delta_color = "#22c55e" if delta >= 0 else "#ef4444"
        delta_html = f'<div style="color:{delta_color};font-size:0.75rem;margin-top:2px">{sign} {abs(delta)} {delta_label}</div>'

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#1e1e2e,#2a2a3e);
            border:1px solid {color}40;
            border-left:4px solid {color};
            border-radius:12px;
            padding:16px 20px;
            margin:4px 0;
        ">
            <div style="color:#9ca3af;font-size:0.72rem;text-transform:uppercase;letter-spacing:0.08em">{icon} {label}</div>
            <div style="color:#f1f5f9;font-size:2rem;font-weight:700;line-height:1.1;margin-top:4px">{value}</div>
            {delta_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def status_badge(status: str) -> str:
    colors = {
        "todo": ("#374151", "#9ca3af"),
        "in_progress": ("#1d4ed8", "#93c5fd"),
        "blocked": ("#991b1b", "#fca5a5"),
        "completed": ("#065f46", "#6ee7b7"),
        "cancelled": ("#374151", "#6b7280"),
    }
    bg, fg = colors.get(status, ("#374151", "#9ca3af"))
    label = status.replace("_", " ").title()
    return f'<span style="background:{bg};color:{fg};padding:2px 8px;border-radius:20px;font-size:0.72rem;font-weight:600">{label}</span>'


def criticality_badge(level: str) -> str:
    colors = {
        "low": ("#14532d", "#86efac"),
        "medium": ("#713f12", "#fde68a"),
        "high": ("#7c2d12", "#fdba74"),
        "critical": ("#7f1d1d", "#fca5a5"),
    }
    bg, fg = colors.get(level, ("#374151", "#9ca3af"))
    return f'<span style="background:{bg};color:{fg};padding:2px 8px;border-radius:4px;font-size:0.7rem;font-weight:700">{level.upper()}</span>'


def env_badge(env: str) -> str:
    colors = {
        "dev": ("#312e81", "#a5b4fc"),
        "staging": ("#713f12", "#fcd34d"),
        "prod": ("#14532d", "#86efac"),
    }
    bg, fg = colors.get(env, ("#374151", "#9ca3af"))
    return f'<span style="background:{bg};color:{fg};padding:2px 8px;border-radius:4px;font-size:0.7rem;font-weight:700">{env.upper()}</span>'


def progress_bar(pct: float, color: str = "#6366f1", height: int = 8) -> str:
    pct = max(0, min(100, pct))
    return f"""
    <div style="background:#1e1e2e;border-radius:99px;height:{height}px;overflow:hidden;margin:4px 0">
        <div style="background:{color};width:{pct}%;height:100%;border-radius:99px;
                    transition:width 0.4s ease;"></div>
    </div>
    """


def alert_banner(message: str, level: str = "warning"):
    colors = {
        "warning": ("#78350f", "#fbbf24"),
        "error": ("#7f1d1d", "#f87171"),
        "info": ("#1e3a5f", "#60a5fa"),
        "success": ("#064e3b", "#34d399"),
    }
    bg, fg = colors.get(level, ("#374151", "#9ca3af"))
    icon = {"warning": "⚠️", "error": "🚨", "info": "ℹ️", "success": "✅"}.get(level, "•")
    st.markdown(
        f'<div style="background:{bg};color:{fg};border-radius:8px;padding:10px 16px;'
        f'font-size:0.85rem;margin:8px 0">{icon} {message}</div>',
        unsafe_allow_html=True,
    )
