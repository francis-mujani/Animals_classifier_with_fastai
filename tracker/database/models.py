from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Float, Boolean,
    DateTime, ForeignKey, UniqueConstraint, Index
)
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(20), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text, default="")
    color = Column(String(7), default="#6366f1")
    icon = Column(String(10), default="📦")
    order_index = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    backlog_items = relationship("BacklogItem", back_populates="module", cascade="all, delete-orphan")
    agent_reports = relationship("AgentReport", back_populates="module", cascade="all, delete-orphan")
    env_progress = relationship("EnvironmentProgress", back_populates="module", cascade="all, delete-orphan")
    milestones = relationship("Milestone", back_populates="module", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Module {self.code}: {self.name}>"


class BacklogItem(Base):
    __tablename__ = "backlog_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"), nullable=False)
    task_id = Column(String(50), unique=True, nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, default="")
    criticality = Column(String(20), default="medium")   # low | medium | high | critical
    current_status = Column(String(20), default="todo")  # todo | in_progress | blocked | completed | cancelled
    milestone = Column(String(100), default="")
    estimated_hours = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    blocked_since = Column(DateTime, nullable=True)

    module = relationship("Module", back_populates="backlog_items")
    history = relationship("TaskHistory", back_populates="task", cascade="all, delete-orphan",
                           foreign_keys="TaskHistory.task_id", primaryjoin="BacklogItem.task_id == TaskHistory.task_id")

    __table_args__ = (
        Index("ix_backlog_module_status", "module_id", "current_status"),
    )

    def __repr__(self):
        return f"<BacklogItem {self.task_id}: {self.current_status}>"


class AgentReport(Base):
    __tablename__ = "agent_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"), nullable=False)
    task_id = Column(String(50), nullable=False)
    agent_name = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)
    environment = Column(String(20), nullable=False)     # dev | staging | prod
    completion_percentage_impact = Column(Integer, default=0)
    content = Column(Text, default="")
    filename = Column(String(200), default="")
    injected_at = Column(DateTime, default=datetime.utcnow)
    version = Column(Integer, default=1)
    is_latest = Column(Boolean, default=True)

    module = relationship("Module", back_populates="agent_reports")

    __table_args__ = (
        Index("ix_reports_task_version", "task_id", "version"),
        Index("ix_reports_env", "environment", "module_id"),
    )

    def __repr__(self):
        return f"<AgentReport {self.task_id} v{self.version} [{self.environment}]>"


class TaskHistory(Base):
    __tablename__ = "task_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    task_id = Column(String(50), ForeignKey("backlog_items.task_id", ondelete="CASCADE"), nullable=False)
    from_status = Column(String(20), nullable=True)
    to_status = Column(String(20), nullable=False)
    changed_at = Column(DateTime, default=datetime.utcnow)
    changed_by = Column(String(100), default="")
    report_id = Column(Integer, ForeignKey("agent_reports.id"), nullable=True)
    comment = Column(Text, default="")

    task = relationship("BacklogItem", back_populates="history",
                        foreign_keys=[task_id],
                        primaryjoin="TaskHistory.task_id == BacklogItem.task_id")

    __table_args__ = (
        Index("ix_history_task_id", "task_id"),
    )


class EnvironmentProgress(Base):
    __tablename__ = "environment_progress"

    id = Column(Integer, primary_key=True, autoincrement=True)
    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"), nullable=False)
    environment = Column(String(20), nullable=False)
    completion_percentage = Column(Float, default=0.0)
    tasks_injected = Column(Integer, default=0)
    last_report_at = Column(DateTime, nullable=True)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    module = relationship("Module", back_populates="env_progress")

    __table_args__ = (
        UniqueConstraint("module_id", "environment", name="uq_env_progress"),
    )


class Milestone(Base):
    __tablename__ = "milestones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text, default="")
    target_date = Column(DateTime, nullable=True)
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    module = relationship("Module", back_populates="milestones")
