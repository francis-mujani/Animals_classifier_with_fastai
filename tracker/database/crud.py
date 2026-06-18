from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import func, desc, and_
from .models import Module, BacklogItem, AgentReport, TaskHistory, EnvironmentProgress, Milestone

STATUS_RANK = {"todo": 0, "in_progress": 1, "blocked": 1, "completed": 2, "cancelled": 2}
VALID_STATUSES = {"todo", "in_progress", "blocked", "completed", "cancelled"}
VALID_ENVIRONMENTS = {"dev", "staging", "prod"}
VALID_CRITICALITIES = {"low", "medium", "high", "critical"}


# ── Modules ────────────────────────────────────────────────────────────────────

def get_all_modules(db: Session):
    return db.query(Module).order_by(Module.order_index, Module.code).all()


def get_module_by_code(db: Session, code: str) -> Optional[Module]:
    return db.query(Module).filter(Module.code == code.upper()).first()


def get_module_by_id(db: Session, module_id: int) -> Optional[Module]:
    return db.query(Module).filter(Module.id == module_id).first()


def create_module(db: Session, code: str, name: str, description: str = "",
                  color: str = "#6366f1", icon: str = "📦") -> Module:
    existing = get_module_by_code(db, code)
    if existing:
        raise ValueError(f"Module with code '{code}' already exists.")
    order = db.query(func.count(Module.id)).scalar()
    m = Module(code=code.upper(), name=name, description=description,
               color=color, icon=icon, order_index=order)
    db.add(m)
    db.commit()
    db.refresh(m)
    _ensure_env_progress(db, m.id)
    return m


def update_module(db: Session, module_id: int, **kwargs) -> Module:
    m = get_module_by_id(db, module_id)
    if not m:
        raise ValueError(f"Module {module_id} not found.")
    for k, v in kwargs.items():
        if hasattr(m, k):
            setattr(m, k, v)
    m.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(m)
    return m


def delete_module(db: Session, module_id: int):
    m = get_module_by_id(db, module_id)
    if not m:
        raise ValueError(f"Module {module_id} not found.")
    db.delete(m)
    db.commit()


def _ensure_env_progress(db: Session, module_id: int):
    for env in VALID_ENVIRONMENTS:
        exists = db.query(EnvironmentProgress).filter_by(module_id=module_id, environment=env).first()
        if not exists:
            db.add(EnvironmentProgress(module_id=module_id, environment=env))
    db.commit()


# ── Backlog ────────────────────────────────────────────────────────────────────

def get_backlog(db: Session, module_id: Optional[int] = None,
                status: Optional[str] = None):
    q = db.query(BacklogItem)
    if module_id:
        q = q.filter(BacklogItem.module_id == module_id)
    if status:
        q = q.filter(BacklogItem.current_status == status)
    return q.order_by(BacklogItem.task_id).all()


def get_task_by_id(db: Session, task_id: str) -> Optional[BacklogItem]:
    return db.query(BacklogItem).filter(BacklogItem.task_id == task_id).first()


def create_backlog_item(db: Session, module_id: int, task_id: str, title: str,
                        description: str = "", criticality: str = "medium",
                        milestone: str = "", estimated_hours: float = 0.0) -> BacklogItem:
    if criticality not in VALID_CRITICALITIES:
        raise ValueError(f"Invalid criticality: {criticality}")
    if db.query(BacklogItem).filter(BacklogItem.task_id == task_id).first():
        raise ValueError(f"Task '{task_id}' already exists.")
    item = BacklogItem(
        module_id=module_id, task_id=task_id, title=title,
        description=description, criticality=criticality,
        milestone=milestone, estimated_hours=estimated_hours,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_backlog_item(db: Session, task_id: str, **kwargs) -> BacklogItem:
    item = get_task_by_id(db, task_id)
    if not item:
        raise ValueError(f"Task '{task_id}' not found.")
    for k, v in kwargs.items():
        if hasattr(item, k):
            setattr(item, k, v)
    item.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(item)
    return item


def delete_backlog_item(db: Session, task_id: str):
    item = get_task_by_id(db, task_id)
    if not item:
        raise ValueError(f"Task '{task_id}' not found.")
    db.delete(item)
    db.commit()


# ── Report Ingestion ───────────────────────────────────────────────────────────

def ingest_report(db: Session, parsed: dict, content: str, filename: str = "") -> dict:
    """
    Core ingestion: applies a parsed .md report to the DB.
    Returns {"report": AgentReport, "task": BacklogItem|None, "conflict": bool, "message": str}
    """
    module_code = parsed.get("module_code", "").upper()
    task_id = parsed.get("task_id", "")
    agent_name = parsed.get("agent_name", "unknown")
    new_status = parsed.get("status", "")
    environment = parsed.get("environment", "dev").lower()
    pct_impact = int(parsed.get("completion_percentage_impact", 0))

    if new_status not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{new_status}'.")
    if environment not in VALID_ENVIRONMENTS:
        raise ValueError(f"Invalid environment '{environment}'.")

    module = get_module_by_code(db, module_code)
    if not module:
        raise ValueError(f"Module '{module_code}' not found. Create it first.")

    # ── Versioning: mark previous reports for this task as non-latest ─────────
    prev_reports = (
        db.query(AgentReport)
        .filter(AgentReport.task_id == task_id, AgentReport.is_latest == True)
        .all()
    )
    next_version = 1
    for r in prev_reports:
        r.is_latest = False
        next_version = max(next_version, r.version + 1)

    report = AgentReport(
        module_id=module.id, task_id=task_id, agent_name=agent_name,
        status=new_status, environment=environment,
        completion_percentage_impact=pct_impact,
        content=content, filename=filename, version=next_version, is_latest=True,
    )
    db.add(report)
    db.flush()

    # ── Update BacklogItem if it exists ───────────────────────────────────────
    task = get_task_by_id(db, task_id)
    conflict = False
    message = "OK"

    if task:
        old_status = task.current_status
        old_rank = STATUS_RANK.get(old_status, 0)
        new_rank = STATUS_RANK.get(new_status, 0)

        if old_rank > new_rank and old_status != new_status:
            conflict = True
            message = (
                f"Conflict: task '{task_id}' is already '{old_status}' "
                f"(rank {old_rank}). Incoming status '{new_status}' (rank {new_rank}) "
                f"is lower. Report versioned as v{next_version}. Task status unchanged."
            )
        else:
            _transition_task_status(db, task, new_status, agent_name, report.id)
            message = f"Task '{task_id}' transitioned from '{old_status}' → '{new_status}'."

    db.commit()

    # ── Recompute env_progress for this module + environment ──────────────────
    _recompute_env_progress(db, module.id, environment, pct_impact)

    return {"report": report, "task": task, "conflict": conflict, "message": message}


def _transition_task_status(db: Session, task: BacklogItem, new_status: str,
                             agent_name: str, report_id: int):
    old_status = task.current_status
    now = datetime.utcnow()

    if new_status == "in_progress" and not task.started_at:
        task.started_at = now
    if new_status == "blocked" and not task.blocked_since:
        task.blocked_since = now
    if new_status != "blocked":
        task.blocked_since = None
    if new_status == "completed" and not task.completed_at:
        task.completed_at = now
    if new_status in ("todo", "in_progress") and task.completed_at:
        task.completed_at = None

    task.current_status = new_status
    task.updated_at = now

    history = TaskHistory(
        task_id=task.task_id, from_status=old_status, to_status=new_status,
        changed_at=now, changed_by=agent_name, report_id=report_id,
    )
    db.add(history)


def _recompute_env_progress(db: Session, module_id: int, environment: str, impact: int):
    ep = (
        db.query(EnvironmentProgress)
        .filter_by(module_id=module_id, environment=environment)
        .first()
    )
    if not ep:
        ep = EnvironmentProgress(module_id=module_id, environment=environment)
        db.add(ep)
    ep.tasks_injected += 1
    ep.completion_percentage = min(100.0, ep.completion_percentage + impact)
    ep.last_report_at = datetime.utcnow()
    ep.last_updated = datetime.utcnow()
    db.commit()


# ── Metrics ────────────────────────────────────────────────────────────────────

def get_global_completion(db: Session) -> float:
    total = db.query(func.count(BacklogItem.id)).scalar() or 0
    done = db.query(func.count(BacklogItem.id)).filter(
        BacklogItem.current_status == "completed"
    ).scalar() or 0
    return round((done / total) * 100, 1) if total else 0.0


def get_module_completion(db: Session) -> list[dict]:
    modules = get_all_modules(db)
    result = []
    for m in modules:
        total = db.query(func.count(BacklogItem.id)).filter(BacklogItem.module_id == m.id).scalar() or 0
        done = db.query(func.count(BacklogItem.id)).filter(
            BacklogItem.module_id == m.id,
            BacklogItem.current_status == "completed"
        ).scalar() or 0
        in_prog = db.query(func.count(BacklogItem.id)).filter(
            BacklogItem.module_id == m.id,
            BacklogItem.current_status == "in_progress"
        ).scalar() or 0
        blocked = db.query(func.count(BacklogItem.id)).filter(
            BacklogItem.module_id == m.id,
            BacklogItem.current_status == "blocked"
        ).scalar() or 0
        result.append({
            "module_id": m.id, "code": m.code, "name": m.name,
            "color": m.color, "icon": m.icon,
            "total": total, "done": done, "in_progress": in_prog, "blocked": blocked,
            "todo": total - done - in_prog - blocked,
            "pct": round((done / total) * 100, 1) if total else 0.0,
        })
    return result


def get_backlog_status_distribution(db: Session) -> dict:
    rows = (
        db.query(BacklogItem.current_status, func.count(BacklogItem.id))
        .group_by(BacklogItem.current_status)
        .all()
    )
    return {r[0]: r[1] for r in rows}


def get_agent_throughput(db: Session, days: int = 30) -> list[dict]:
    since = datetime.utcnow() - timedelta(days=days)
    rows = (
        db.query(
            func.date(AgentReport.injected_at).label("day"),
            func.count(AgentReport.id).label("count"),
        )
        .filter(AgentReport.injected_at >= since, AgentReport.is_latest == True)
        .group_by(func.date(AgentReport.injected_at))
        .order_by("day")
        .all()
    )
    return [{"day": str(r.day), "count": r.count} for r in rows]


def get_agent_contribution(db: Session) -> list[dict]:
    rows = (
        db.query(AgentReport.agent_name, func.count(AgentReport.id).label("cnt"))
        .filter(AgentReport.is_latest == True)
        .group_by(AgentReport.agent_name)
        .order_by(desc("cnt"))
        .all()
    )
    return [{"agent": r.agent_name, "reports": r.cnt} for r in rows]


def get_revision_rates(db: Session) -> list[dict]:
    rows = (
        db.query(AgentReport.task_id, func.max(AgentReport.version).label("max_ver"))
        .group_by(AgentReport.task_id)
        .having(func.max(AgentReport.version) > 1)
        .order_by(desc("max_ver"))
        .all()
    )
    return [{"task_id": r.task_id, "revisions": r.max_ver} for r in rows]


def get_blocked_tasks(db: Session) -> list[dict]:
    items = db.query(BacklogItem).filter(BacklogItem.current_status == "blocked").all()
    now = datetime.utcnow()
    result = []
    for t in items:
        since = t.blocked_since or t.updated_at
        hours_blocked = (now - since).total_seconds() / 3600 if since else 0
        result.append({
            "task_id": t.task_id, "title": t.title, "module_id": t.module_id,
            "criticality": t.criticality,
            "blocked_since": since, "hours_blocked": round(hours_blocked, 1),
            "critical": hours_blocked > 24,
        })
    return sorted(result, key=lambda x: x["hours_blocked"], reverse=True)


def get_lead_times(db: Session) -> list[dict]:
    completed = (
        db.query(BacklogItem)
        .filter(
            BacklogItem.current_status == "completed",
            BacklogItem.started_at.isnot(None),
            BacklogItem.completed_at.isnot(None),
        )
        .all()
    )
    result = []
    for t in completed:
        delta = (t.completed_at - t.started_at).total_seconds() / 3600
        result.append({"task_id": t.task_id, "lead_time_hours": round(delta, 2),
                        "module_id": t.module_id})
    return result


def get_environment_matrix(db: Session) -> list[dict]:
    modules = get_all_modules(db)
    rows = []
    for m in modules:
        row = {"module_code": m.code, "module_name": m.name, "color": m.color}
        for env in ["dev", "staging", "prod"]:
            ep = next((e for e in m.env_progress if e.environment == env), None)
            row[env] = round(ep.completion_percentage, 1) if ep else 0.0
            row[f"{env}_injected"] = ep.tasks_injected if ep else 0
        rows.append(row)
    return rows


def get_recent_activity(db: Session, limit: int = 20) -> list[dict]:
    rows = (
        db.query(AgentReport)
        .order_by(desc(AgentReport.injected_at))
        .limit(limit)
        .all()
    )
    result = []
    for r in rows:
        result.append({
            "task_id": r.task_id, "agent_name": r.agent_name,
            "status": r.status, "environment": r.environment,
            "injected_at": r.injected_at, "version": r.version,
            "module_id": r.module_id,
        })
    return result


def get_milestones(db: Session, module_id: Optional[int] = None) -> list[Milestone]:
    q = db.query(Milestone)
    if module_id:
        q = q.filter(Milestone.module_id == module_id)
    return q.order_by(Milestone.target_date).all()


def create_milestone(db: Session, module_id: int, name: str,
                     description: str = "", target_date: Optional[datetime] = None) -> Milestone:
    m = Milestone(module_id=module_id, name=name, description=description, target_date=target_date)
    db.add(m)
    db.commit()
    db.refresh(m)
    return m
