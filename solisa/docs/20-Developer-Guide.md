# 20 - Developer-Guide.md

# Guide développeur — SOLISA FATSHI

## 1. Objectif

Fournir les conventions et pratiques communes pour développer, relire, tester et faire évoluer Solisa Fatshi.

---

# 2. Stack de référence

## Backend
- Python 3.12+
- FastAPI
- SQLAlchemy
- Pydantic
- Alembic
- PostgreSQL
- Pytest
- Ruff
- MyPy

## Mobile
- Flutter
- Dart
- Riverpod
- Dio
- GoRouter
- Firebase Messaging
- flutter_secure_storage

## Administration
- React ou Next.js
- TypeScript
- TanStack Query
- formulaire avec validation typée

## Infrastructure
- Docker
- Docker Compose
- Nginx
- GitHub Actions
- PostgreSQL managé ou conteneurisé selon environnement

---

# 3. Organisation du dépôt

```text
solisa/
├── backend/
│   ├── app/
│   ├── tests/
│   ├── alembic/
│   └── pyproject.toml
├── mobile/
│   ├── lib/
│   ├── test/
│   └── pubspec.yaml
├── admin/
│   ├── src/
│   └── package.json
├── infrastructure/
│   ├── docker/
│   └── nginx/
├── docs/
└── .github/workflows/
```

---

# 4. Principes de code

- séparation claire des responsabilités ;
- aucune logique métier dans les routes ;
- validation d'entrée systématique ;
- accès base centralisé dans des repositories ;
- services métier testables ;
- aucune donnée sensible dans les logs ;
- fonctions courtes et explicites ;
- noms en anglais dans le code ;
- documentation en français possible dans `/docs`.

---

# 5. Structure backend recommandée

```text
app/
├── core/
│   ├── config.py
│   ├── security.py
│   ├── logging.py
│   └── exceptions.py
├── db/
│   ├── session.py
│   └── base.py
├── modules/
│   ├── auth/
│   ├── users/
│   ├── questions/
│   ├── supports/
│   ├── responses/
│   ├── notifications/
│   └── audit/
├── main.py
└── dependencies.py
```

Chaque module peut contenir :

```text
router.py
schemas.py
models.py
service.py
repository.py
permissions.py
```

---

# 6. Conventions API

- préfixe `/api/v1` ;
- JSON uniquement ;
- UUID pour les identifiants ;
- timestamps UTC ;
- pagination sur toutes les listes ;
- erreurs standardisées ;
- versionning explicite ;
- documentation OpenAPI activée hors production publique si nécessaire.

---

# 7. Gestion des erreurs

Créer des exceptions métier explicites :

- `QuestionNotFound`
- `QuestionAlreadySupported`
- `UnauthorizedAction`
- `InvalidOtp`
- `OtpExpired`
- `UserSuspended`

Toutes doivent être converties en réponses HTTP cohérentes.

---

# 8. Transactions

Une transaction doit englober les opérations atomiques.

Exemple publication d'une réponse :

1. vérifier les permissions ;
2. publier la réponse ;
3. mettre à jour la question ;
4. créer l'audit ;
5. créer la notification ;
6. commit.

L'envoi Firebase peut être asynchrone après persistance.

---

# 9. Conventions mobile

Structure par fonctionnalité :

```text
features/questions/
├── data/
├── domain/
├── application/
└── presentation/
```

Règles :

- aucun appel API directement dans les widgets ;
- états de chargement explicites ;
- gestion centralisée des erreurs ;
- navigation typée ;
- tokens dans secure storage ;
- retry manuel visible en cas de panne réseau.

---

# 10. Gestion de configuration

Les environnements doivent être séparés :

- local ;
- development ;
- staging ;
- production.

Aucun secret codé en dur.

---

# 11. Qualité

Avant merge :

- lint OK ;
- tests OK ;
- typage OK ;
- migrations présentes si schéma modifié ;
- documentation mise à jour ;
- review approuvée.

---

# 12. Revue de code

Checklist :

- logique correcte ;
- sécurité respectée ;
- règles métier couvertes ;
- tests suffisants ;
- lisibilité ;
- performance ;
- aucune duplication évitable ;
- aucun secret ;
- compatibilité migrations.

---

# 13. Feature flags

Pour les fonctions risquées ou futures, utiliser des feature flags.

Exemples :

- retrait de soutien ;
- signalement ;
- publication automatique ;
- statistiques avancées.

---

# 14. Documentation obligatoire

Toute nouvelle fonctionnalité doit mettre à jour :

- PRD ou SRS si nécessaire ;
- API ;
- règles métier ;
- tests ;
- release notes.

---

# 15. Définition de prêt

Une user story est prête lorsque :

- besoin compris ;
- critères d'acceptation définis ;
- dépendances identifiées ;
- maquette disponible si nécessaire ;
- impacts API/BDD connus.

---

# 16. Définition de terminé

Une user story est terminée lorsque :

- code fusionné ;
- tests passent ;
- documentation à jour ;
- déployée en recette ;
- critères d'acceptation validés ;
- aucun bug critique ouvert.
