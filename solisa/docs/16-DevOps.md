# 16 - DevOps.md

# DevOps — SOLISA FATSHI

## 1. Objectif

Définir l'organisation des environnements, de l'intégration continue, du déploiement continu, du monitoring et de la gestion des versions.

---

# 2. Dépôts

Structure recommandée :

```text
solisa/
├── backend/
├── mobile/
├── admin/
├── infrastructure/
├── docs/
└── .github/
```

---

# 3. Branches Git

- `main` : production
- `develop` : intégration
- `feature/*` : nouvelles fonctionnalités
- `fix/*` : corrections
- `release/*` : préparation de version
- `hotfix/*` : correctifs urgents

---

# 4. Conventions de commit

Format recommandé :

```text
type(scope): description
```

Types :

- feat
- fix
- docs
- refactor
- test
- chore
- ci
- perf

Exemple :

```text
feat(auth): add OTP verification endpoint
```

---

# 5. Pull Requests

Toute modification doit passer par une Pull Request.

Critères :

- description claire ;
- issue liée ;
- tests ajoutés ;
- CI réussie ;
- revue approuvée ;
- aucun secret dans le code.

---

# 6. Pipeline CI backend

Étapes :

1. checkout ;
2. installation Python ;
3. installation dépendances ;
4. lint ;
5. type checking ;
6. tests unitaires ;
7. tests d'intégration ;
8. build Docker ;
9. scan de sécurité ;
10. publication de l'image.

Outils possibles :

- Ruff
- MyPy
- Pytest
- Bandit
- Trivy
- Docker Buildx

---

# 7. Pipeline CI mobile

Étapes :

1. checkout ;
2. installation Flutter ;
3. `flutter pub get` ;
4. analyse statique ;
5. tests unitaires ;
6. tests widgets ;
7. build Android ;
8. build iOS selon runner disponible.

---

# 8. Pipeline CI admin

Étapes :

- installation dépendances ;
- lint ;
- tests ;
- build ;
- scan dépendances ;
- publication artefact.

---

# 9. Déploiement continu

## Développement

Déploiement automatique après merge sur `develop`.

## Recette

Déploiement après création d'une release candidate.

## Production

Déploiement manuel contrôlé après validation.

---

# 10. Versioning

Utiliser Semantic Versioning :

```text
MAJOR.MINOR.PATCH
```

Exemples :

- 1.0.0
- 1.1.0
- 1.1.1

---

# 11. Gestion des migrations

- Alembic obligatoire.
- Toute modification de schéma doit avoir une migration.
- Les migrations doivent être réversibles si possible.
- Les migrations critiques doivent être testées en recette.

---

# 12. Observabilité

## Logs

- format JSON ;
- request ID ;
- user ID pseudonymisé ;
- niveau configurable ;
- centralisation.

## Métriques

- latence API ;
- taux d'erreur ;
- requêtes par minute ;
- connexions DB ;
- files de tâches ;
- échecs notifications.

## Traces

Prévoir OpenTelemetry à moyen terme.

---

# 13. Alertes

Alertes minimum :

- API indisponible ;
- taux d'erreur élevé ;
- latence anormale ;
- base inaccessible ;
- espace disque faible ;
- sauvegarde échouée ;
- taux d'échec FCM élevé.

---

# 14. Sécurité CI/CD

- secrets via GitHub Actions Secrets ou secret manager ;
- permissions minimales ;
- runners maîtrisés ;
- dépendances scannées ;
- images scannées ;
- artefacts signés si possible.

---

# 15. Rollback

Chaque déploiement doit permettre :

- retour image précédente ;
- restauration configuration ;
- rollback applicatif ;
- procédure base documentée.

---

# 16. Critères d’acceptation

- les tests s’exécutent automatiquement ;
- une image Docker versionnée est produite ;
- les secrets ne sont jamais exposés ;
- les environnements sont distincts ;
- le rollback est documenté ;
- le monitoring est actif.
