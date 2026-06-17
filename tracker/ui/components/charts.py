import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


DARK_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#cbd5e1", family="Inter, sans-serif", size=12),
    margin=dict(l=10, r=10, t=30, b=10),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#cbd5e1")),
)

STATUS_COLORS = {
    "todo": "#475569",
    "in_progress": "#3b82f6",
    "blocked": "#ef4444",
    "completed": "#22c55e",
    "cancelled": "#6b7280",
}
ENV_COLORS = {"dev": "#818cf8", "staging": "#fbbf24", "prod": "#34d399"}


def gauge_chart(value: float, title: str = "Global Completion", color: str = "#6366f1"):
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        delta={"reference": 50, "valueformat": ".1f", "suffix": "%"},
        title={"text": title, "font": {"size": 14, "color": "#cbd5e1"}},
        number={"suffix": "%", "font": {"size": 36, "color": "#f1f5f9"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#475569",
                     "tickfont": {"color": "#94a3b8", "size": 10}},
            "bar": {"color": color, "thickness": 0.25},
            "bgcolor": "#1e1e2e",
            "bordercolor": "#374151",
            "steps": [
                {"range": [0, 33], "color": "#1e1e2e"},
                {"range": [33, 66], "color": "#1a1a2e"},
                {"range": [66, 100], "color": "#16213e"},
            ],
            "threshold": {"line": {"color": "#f59e0b", "width": 3}, "value": 75},
        },
    ))
    fig.update_layout(**DARK_LAYOUT, height=220)
    return fig


def backlog_donut(distribution: dict):
    labels = list(distribution.keys())
    values = list(distribution.values())
    colors = [STATUS_COLORS.get(l, "#475569") for l in labels]
    fig = go.Figure(go.Pie(
        labels=[l.replace("_", " ").title() for l in labels],
        values=values,
        hole=0.65,
        marker=dict(colors=colors, line=dict(color="#0f0f1a", width=2)),
        textinfo="label+percent",
        textfont=dict(color="#cbd5e1", size=11),
        hovertemplate="%{label}: %{value} tasks<extra></extra>",
    ))
    fig.update_layout(**DARK_LAYOUT, height=280,
                      annotations=[dict(text=f"{sum(values)}<br>tasks",
                                        x=0.5, y=0.5, font_size=16,
                                        font_color="#f1f5f9", showarrow=False)])
    return fig


def module_progress_bars(module_data: list[dict]):
    if not module_data:
        return go.Figure()
    df = pd.DataFrame(module_data).sort_values("pct", ascending=True)
    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=df["code"], x=df["todo"], name="To Do",
        orientation="h", marker_color="#475569",
        hovertemplate="%{y}: %{x} tasks<extra>To Do</extra>",
    ))
    fig.add_trace(go.Bar(
        y=df["code"], x=df["in_progress"], name="In Progress",
        orientation="h", marker_color="#3b82f6",
        hovertemplate="%{y}: %{x} tasks<extra>In Progress</extra>",
    ))
    fig.add_trace(go.Bar(
        y=df["code"], x=df["blocked"], name="Blocked",
        orientation="h", marker_color="#ef4444",
        hovertemplate="%{y}: %{x} tasks<extra>Blocked</extra>",
    ))
    fig.add_trace(go.Bar(
        y=df["code"], x=df["done"], name="Completed",
        orientation="h", marker_color="#22c55e",
        hovertemplate="%{y}: %{x} tasks<extra>Completed</extra>",
    ))
    fig.update_layout(
        **DARK_LAYOUT, barmode="stack", height=max(280, len(df) * 44),
        xaxis=dict(gridcolor="#1e293b", zerolinecolor="#334155"),
        yaxis=dict(tickfont=dict(size=11)),
    )
    return fig


def velocity_line_chart(series: list[dict]):
    if not series:
        return go.Figure()
    df = pd.DataFrame(series)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["day"], y=df["count"],
        mode="lines+markers",
        line=dict(color="#6366f1", width=2, shape="spline"),
        marker=dict(color="#6366f1", size=5),
        fill="tozeroy",
        fillcolor="rgba(99,102,241,0.12)",
        name="Reports injected",
        hovertemplate="%{x}: %{y} reports<extra></extra>",
    ))
    fig.update_layout(
        **DARK_LAYOUT, height=200,
        xaxis=dict(gridcolor="#1e293b", tickfont=dict(size=10)),
        yaxis=dict(gridcolor="#1e293b", tickfont=dict(size=10), title="Reports"),
    )
    return fig


def agent_contribution_pie(data: list[dict]):
    if not data:
        return go.Figure()
    labels = [d["agent"] for d in data]
    values = [d["reports"] for d in data]
    palette = ["#6366f1", "#8b5cf6", "#ec4899", "#f59e0b", "#06b6d4", "#22c55e"]
    colors = [palette[i % len(palette)] for i in range(len(labels))]
    fig = go.Figure(go.Pie(
        labels=labels, values=values, hole=0.5,
        marker=dict(colors=colors, line=dict(color="#0f0f1a", width=2)),
        textinfo="label+value",
        textfont=dict(color="#cbd5e1", size=11),
        hovertemplate="%{label}: %{value} reports (%{percent})<extra></extra>",
    ))
    fig.update_layout(**DARK_LAYOUT, height=260,
                      annotations=[dict(text="Agents", x=0.5, y=0.5, font_size=13,
                                        font_color="#94a3b8", showarrow=False)])
    return fig


def environment_heatmap(matrix: list[dict]):
    if not matrix:
        return go.Figure()
    modules = [r["module_code"] for r in matrix]
    envs = ["dev", "staging", "prod"]
    z = [[r[env] for env in envs] for r in matrix]

    fig = go.Figure(go.Heatmap(
        z=z, x=["Dev", "Staging", "Prod"], y=modules,
        colorscale=[
            [0, "#1e1e2e"], [0.33, "#312e81"], [0.66, "#1d4ed8"], [1, "#22c55e"]
        ],
        zmin=0, zmax=100,
        text=[[f"{v:.0f}%" for v in row] for row in z],
        texttemplate="%{text}",
        textfont=dict(size=12, color="#f1f5f9"),
        showscale=True,
        colorbar=dict(
            ticksuffix="%", tickfont=dict(color="#94a3b8"),
            bgcolor="rgba(0,0,0,0)", bordercolor="#374151",
        ),
        hoverongaps=False,
        hovertemplate="%{y} / %{x}: %{z:.1f}%<extra></extra>",
    ))
    fig.update_layout(
        **DARK_LAYOUT, height=max(220, len(modules) * 40),
        xaxis=dict(side="top", tickfont=dict(size=12, color="#cbd5e1")),
        yaxis=dict(tickfont=dict(size=11, color="#cbd5e1")),
    )
    return fig


def lead_time_histogram(values: list[float], avg: float, median: float):
    if not values:
        return go.Figure()
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=values, nbinsx=20,
        marker_color="#6366f1", marker_line_color="#0f0f1a", marker_line_width=1,
        opacity=0.85, name="Lead time",
        hovertemplate="Range: %{x}h — Count: %{y}<extra></extra>",
    ))
    for val, label, color in [(avg, f"Avg {avg}h", "#f59e0b"), (median, f"Median {median}h", "#22c55e")]:
        fig.add_vline(x=val, line_color=color, line_dash="dash", line_width=1.5,
                      annotation_text=label,
                      annotation_font_color=color, annotation_font_size=11)
    fig.update_layout(
        **DARK_LAYOUT, height=220,
        xaxis=dict(title="Hours", gridcolor="#1e293b"),
        yaxis=dict(title="Tasks", gridcolor="#1e293b"),
    )
    return fig


def revision_bar_chart(data: list[dict]):
    if not data:
        return go.Figure()
    df = pd.DataFrame(data).sort_values("revisions", ascending=False).head(15)
    fig = go.Figure(go.Bar(
        x=df["task_id"], y=df["revisions"],
        marker=dict(
            color=df["revisions"],
            colorscale=[[0, "#312e81"], [0.5, "#7c3aed"], [1, "#ef4444"]],
            showscale=False,
            line=dict(color="#0f0f1a", width=1),
        ),
        hovertemplate="%{x}: %{y} revisions<extra></extra>",
    ))
    fig.update_layout(
        **DARK_LAYOUT, height=220,
        xaxis=dict(tickangle=-45, tickfont=dict(size=10), gridcolor="#1e293b"),
        yaxis=dict(title="Revisions", gridcolor="#1e293b"),
    )
    return fig
