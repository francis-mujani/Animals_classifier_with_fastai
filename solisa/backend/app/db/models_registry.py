"""Importe tous les modèles pour que Base.metadata les connaisse
(utilisé par Alembic autogenerate et par les tests)."""

from app.modules.auth.models import OtpCode, RefreshToken  # noqa: F401
from app.modules.audit.models import AuditLog  # noqa: F401
from app.modules.categories.models import Category  # noqa: F401
from app.modules.moderation.models import Report  # noqa: F401
from app.modules.notifications.models import DeviceToken, Notification  # noqa: F401
from app.modules.questions.models import Question  # noqa: F401
from app.modules.responses.models import Response, ResponseRevision  # noqa: F401
from app.modules.supports.models import Support  # noqa: F401
from app.modules.users.models import User  # noqa: F401
