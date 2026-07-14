import enum


class UserRole(str, enum.Enum):
    CITIZEN = "CITIZEN"
    MODERATOR = "MODERATOR"
    ADMIN = "ADMIN"
    SUPER_ADMIN = "SUPER_ADMIN"


class UserStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    SUSPENDED = "SUSPENDED"
    BLOCKED = "BLOCKED"
    DELETED = "DELETED"


class QuestionStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_REVIEW = "PENDING_REVIEW"
    PUBLISHED = "PUBLISHED"
    UNDER_REVIEW = "UNDER_REVIEW"
    ANSWERED = "ANSWERED"
    REJECTED = "REJECTED"
    HIDDEN = "HIDDEN"
    CLOSED = "CLOSED"
    DELETED = "DELETED"


class ResponseStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    PUBLISHED = "PUBLISHED"
    REJECTED = "REJECTED"
    ARCHIVED = "ARCHIVED"


class ReportReason(str, enum.Enum):
    SPAM = "SPAM"
    THREAT = "THREAT"
    PERSONAL_DATA = "PERSONAL_DATA"
    ILLEGAL_CONTENT = "ILLEGAL_CONTENT"
    IMPERSONATION = "IMPERSONATION"
    OTHER = "OTHER"


class ReportStatus(str, enum.Enum):
    OPEN = "OPEN"
    REVIEWED = "REVIEWED"
    DISMISSED = "DISMISSED"


class DevicePlatform(str, enum.Enum):
    ANDROID = "ANDROID"
    IOS = "IOS"
