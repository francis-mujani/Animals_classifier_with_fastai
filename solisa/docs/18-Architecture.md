# 18 - Architecture.md

# Architecture globale — SOLISA FATSHI

## 1. Objectif

Définir l’architecture cible du MVP et ses principes d’évolution.

---

# 2. Choix architectural

Pour le MVP, l’architecture recommandée est un monolithe modulaire.

Raisons :

- vitesse de développement ;
- simplicité d’exploitation ;
- coût limité ;
- cohérence transactionnelle ;
- capacité d’évolution suffisante.

---

# 3. Composants principaux

## Application mobile

Technologie :

- Flutter
- Riverpod
- Dio
- Firebase Messaging
- Secure Storage

## Portail d’administration

Technologie possible :

- React
- Next.js
- TypeScript

## Backend

Technologie :

- FastAPI
- SQLAlchemy
- Pydantic
- Alembic
- Pytest

## Base de données

- PostgreSQL

## Notifications

- Firebase Cloud Messaging

## OTP

- fournisseur SMS externe

---

# 4. Architecture logique

```text
Clients
├── Mobile Flutter
└── Admin Web
        |
        v
Nginx / API Gateway
        |
        v
FastAPI Monolithe Modulaire
├── Auth
├── Users
├── Questions
├── Supports
├── Responses
├── Moderation
├── Notifications
├── Admin
└── Audit
        |
        v
PostgreSQL
```

---

# 5. Architecture backend interne

Chaque module suit une séparation claire :

```text
module/
├── router.py
├── schemas.py
├── service.py
├── repository.py
├── models.py
└── permissions.py
```

---

# 6. Flux principal

```text
Requête
  |
Middleware sécurité
  |
Route
  |
Service métier
  |
Repository
  |
PostgreSQL
```

---

# 7. Architecture mobile

```text
lib/
├── core/
├── shared/
├── features/
│   ├── auth/
│   ├── home/
│   ├── questions/
│   ├── responses/
│   ├── notifications/
│   └── profile/
└── app.dart
```

---

# 8. Sécurité

- HTTPS ;
- JWT ;
- refresh token ;
- RBAC ;
- MFA admin ;
- journal d’audit ;
- secrets externes ;
- rate limiting.

---

# 9. Résilience

- retries contrôlés ;
- timeouts ;
- circuit breaker futur ;
- file asynchrone pour notifications ;
- health checks ;
- sauvegardes.

---

# 10. Performance

- pagination ;
- index PostgreSQL ;
- cache futur ;
- requêtes optimisées ;
- compression HTTP ;
- CDN futur pour ressources statiques.

---

# 11. Scalabilité

Étapes d’évolution :

## Phase 1

Monolithe modulaire sur une seule instance.

## Phase 2

Plusieurs instances FastAPI derrière un load balancer.

## Phase 3

Extraction de services spécifiques :

- notifications ;
- recherche ;
- analytics ;
- IA.

---

# 12. Données

PostgreSQL reste la source de vérité.

Utilisation :

- transactions ;
- contraintes ;
- index ;
- audit ;
- JSONB pour payloads flexibles.

---

# 13. Disponibilité

MVP :

- disponibilité cible 99 % ;
- sauvegarde quotidienne ;
- monitoring ;
- rollback ;
- réplication future.

---

# 14. Architecture événementielle future

Événements possibles :

- `QuestionCreated`
- `QuestionPublished`
- `QuestionRejected`
- `ResponsePublished`
- `SupportAdded`
- `UserSuspended`

Dans le MVP, ces événements peuvent être gérés en interne. Une file de messages peut être introduite plus tard.

---

# 15. Décisions d’architecture

## ADR-001

Monolithe modulaire plutôt que microservices.

## ADR-002

PostgreSQL comme base principale.

## ADR-003

Flutter pour mobile multiplateforme.

## ADR-004

FastAPI pour rapidité de développement et documentation OpenAPI.

## ADR-005

Firebase Cloud Messaging pour les notifications push.

---

# 16. Critères d’acceptation

- séparation claire des modules ;
- dépendances maîtrisées ;
- API versionnée ;
- migrations automatiques ;
- tests ;
- logs ;
- health checks ;
- sécurité appliquée côté backend.
