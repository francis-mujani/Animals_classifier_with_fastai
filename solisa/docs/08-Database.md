# Database Design

## Base
PostgreSQL 16

## Note de révision

Ce document a été corrigé pour rester cohérent avec 03-SRS.md, 13-Security.md,
14-Notifications.md, 17-UML.md et 12-Admin.md :

- ajout de `role` sur `users` (RBAC : CITIZEN, MODERATOR, ADMIN, SUPER_ADMIN) ;
- ajout de `status`, `institution_name`, renommage `admin_id` -> `author_user_id`
  sur `responses` (workflow DRAFT -> PENDING_APPROVAL -> PUBLISHED -> ARCHIVED) ;
- ajout de la table `audit_logs` (BR-008, NFR-006, section 9 de 13-Security.md) ;
- ajout de la table `device_tokens` (14-Notifications.md §8) ;
- ajout de la table `refresh_tokens` (révocation et détection de réutilisation,
  13-Security.md §7) ;
- ajout de la table `reports` (signalements citoyens, FR-MOD-005).

## Tables principales

### users
- id (UUID, PK)
- phone (unique, nullable pour les comptes administratifs créés sans OTP)
- display_name
- province
- city
- language
- role (CITIZEN, MODERATOR, ADMIN, SUPER_ADMIN)
- password_hash (nullable, requis pour MODERATOR/ADMIN/SUPER_ADMIN)
- mfa_secret (nullable, requis pour MODERATOR/ADMIN/SUPER_ADMIN)
- status (ACTIVE, SUSPENDED, BLOCKED, DELETED)
- created_at
- updated_at

### categories
- id (UUID, PK)
- name
- slug
- display_order
- is_active
- created_at
- updated_at

### questions
- id (UUID, PK)
- user_id (FK users)
- category_id (FK categories)
- title
- content
- status (DRAFT, PENDING_REVIEW, PUBLISHED, UNDER_REVIEW, ANSWERED, REJECTED, HIDDEN, CLOSED, DELETED)
- moderation_reason
- support_count
- published_at
- created_at
- updated_at
- deleted_at

### supports
- id (UUID, PK)
- question_id (FK questions)
- user_id (FK users)
- created_at
- UNIQUE(question_id, user_id)

### responses
- id (UUID, PK)
- question_id (FK questions)
- author_user_id (FK users)
- institution_name
- content
- status (DRAFT, PENDING_APPROVAL, PUBLISHED, REJECTED, ARCHIVED)
- published_at
- created_at
- updated_at

### response_revisions
- id (UUID, PK)
- response_id (FK responses)
- content
- edited_by_user_id (FK users)
- created_at

Historise chaque correction d'une réponse déjà publiée (BR-007, FR-RESPONSE-005).

### notifications
- id (UUID, PK)
- user_id (FK users)
- type
- title
- body
- payload (JSONB)
- is_read
- sent_at
- read_at
- created_at

### device_tokens
- id (UUID, PK)
- user_id (FK users)
- token (unique)
- platform (ANDROID, IOS)
- is_active
- last_seen_at
- created_at

### refresh_tokens
- id (UUID, PK)
- user_id (FK users)
- token_hash (unique)
- revoked_at (nullable)
- replaced_by_token_id (nullable, FK refresh_tokens, détection de réutilisation)
- expires_at
- created_at

### reports
- id (UUID, PK)
- question_id (FK questions)
- reporter_user_id (FK users)
- reason (SPAM, THREAT, PERSONAL_DATA, ILLEGAL_CONTENT, IMPERSONATION, OTHER)
- details
- status (OPEN, REVIEWED, DISMISSED)
- created_at
- reviewed_at

### audit_logs
- id (UUID, PK)
- actor_user_id (FK users, nullable si acteur système)
- action
- entity_type
- entity_id
- old_values (JSONB)
- new_values (JSONB)
- ip_address
- request_id
- result
- created_at

## Index
- users(phone)
- users(role)
- questions(status)
- questions(category_id)
- questions(user_id)
- supports(question_id)
- responses(question_id)
- notifications(user_id, is_read)
- device_tokens(user_id)
- refresh_tokens(user_id)
- refresh_tokens(token_hash)
- reports(question_id)
- audit_logs(entity_type, entity_id)
- audit_logs(actor_user_id)

## Relations
User 1---N Questions
User 1---N Supports
User 1---N DeviceTokens
User 1---N RefreshTokens
User 1---N Reports (en tant que reporter)
Question 1---N Supports
Question 1---1 Response (0..1)
Question 1---N Reports
Response 1---N ResponseRevisions
Category 1---N Questions
