from datetime import datetime, timedelta
from statistics import mean, median
from sqlalchemy.orm import Session
from database import crud


def compute_dashboard_kpis(db: Session) -> dict:
    backlog = crud.get_backlog(db)
    total = len(backlog)
    done = sum(1 for t in backlog if t.current_status == "completed")
    in_prog = sum(1 for t in backlog if t.current_status == "in_progress")
    blocked_list = crud.get_blocked_tasks(db)
    blocked = len(blocked_list)
    critical_blocks = sum(1 for b in blocked_list if b["critical"])

    modules = crud.get_all_modules(db)
    reports_today = _count_reports_today(db)

    lead_times = crud.get_lead_times(db)
    avg_lead = round(mean(lt["lead_time_hours"] for lt in lead_times), 1) if lead_times else 0

    revision_data = crud.get_revision_rates(db)
    revision_rate = round(len(revision_data) / max(total, 1) * 100, 1)

    return {
        "total_tasks": total,
        "done": done,
        "in_progress": in_prog,
        "blocked": blocked,
        "critical_blocks": critical_blocks,
        "global_pct": round(done / max(total, 1) * 100, 1),
        "total_modules": len(modules),
        "reports_today": reports_today,
        "avg_lead_time_h": avg_lead,
        "revision_rate_pct": revision_rate,
    }


def _count_reports_today(db: Session) -> int:
    from database.models import AgentReport
    from sqlalchemy import func
    today = datetime.utcnow().date()
    return (
        db.query(func.count(AgentReport.id))
        .filter(func.date(AgentReport.injected_at) == today)
        .scalar() or 0
    )


def compute_velocity_series(db: Session, days: int = 30) -> list[dict]:
    throughput = crud.get_agent_throughput(db, days)
    if not throughput:
        return []
    # Fill gaps with 0
    start = datetime.utcnow().date() - timedelta(days=days)
    date_map = {r["day"]: r["count"] for r in throughput}
    series = []
    for i in range(days + 1):
        d = str(start + timedelta(days=i))
        series.append({"day": d, "count": date_map.get(d, 0)})
    return series


def compute_lead_time_histogram(db: Session) -> dict:
    lead_times = crud.get_lead_times(db)
    if not lead_times:
        return {"values": [], "avg": 0, "median": 0, "min": 0, "max": 0}
    values = [lt["lead_time_hours"] for lt in lead_times]
    return {
        "values": values,
        "avg": round(mean(values), 1),
        "median": round(median(values), 1),
        "min": round(min(values), 1),
        "max": round(max(values), 1),
    }
