# SOLISA FATSHI

Plateforme de dialogue citoyen entre les citoyens de la République
Démocratique du Congo et la Présidence.

> Développé temporairement dans un sous-dossier de `Animals_classifier_with_fastai`
> en attendant la migration vers son propre dépôt `solisa-fatshi`
> (blocage : ajout du repo à la session non finalisé, cf. historique de
> conversation). CI scopée à `solisa/**` pour ne pas interférer avec le
> reste du dépôt.

## Structure

```
solisa/
├── docs/            # 23 documents de spécification (Vision, PRD, SRS, ...)
├── backend/         # API FastAPI + PostgreSQL + Alembic
├── mobile/          # App Flutter (citoyen)
├── admin/           # Portail Next.js (modérateurs/admins)
├── infrastructure/  # nginx, config partagée
└── docker-compose.yml
```

## État — Phase 1 (Fondations techniques)

Critère de sortie visé (19-Roadmap.md §3) : **connexion fonctionnelle** +
**pipeline CI opérationnel**.

| Composant | État | Vérifié comment |
|---|---|---|
| Backend (FastAPI, auth OTP, Alembic) | ✅ Fonctionnel | `pytest` (10/10), `ruff`, `mypy` — tous verts |
| Mobile (Flutter, Splash→Login OTP→Home) | ⚠️ Écrit, non compilé | Pas de SDK Flutter dans cet environnement ; à valider avec `flutter analyze`/`flutter test` (voir `mobile/README.md`) |
| Admin (Next.js, écran de connexion) | ✅ Fonctionnel | `npm run lint` + `npm run build` réussis |
| Docker Compose (api, postgres, nginx, admin) | ✅ Config validée | `docker compose config` (pas de daemon Docker disponible ici pour un run complet) |
| CI GitHub Actions (backend/mobile/admin) | ✅ Écrite | YAML validé, scope `solisa/**` |

## Démarrage rapide

```bash
cd solisa
cp backend/.env.example backend/.env
docker compose up -d --build
docker compose exec api alembic upgrade head
```

API : http://localhost:8000/docs · Admin : http://localhost:3000 ·
Via nginx : http://localhost (proxy vers les deux).

## Prochaine étape

Phase 2 (19-Roadmap.md) : création de question, catégories, historique,
liste publique, détail, modération.
