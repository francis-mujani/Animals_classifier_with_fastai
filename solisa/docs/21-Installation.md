# 21 - Installation.md

# Guide d’installation — SOLISA FATSHI

## 1. Prérequis

Installer :

- Git
- Docker
- Docker Compose
- Python 3.12+
- Flutter SDK
- Node.js LTS
- PostgreSQL client optionnel
- Make optionnel

---

# 2. Cloner le dépôt

```bash
git clone <repository-url>
cd solisa
```

---

# 3. Variables d’environnement backend

Créer :

```bash
cp backend/.env.example backend/.env
```

Variables minimum :

```env
APP_ENV=local
DATABASE_URL=postgresql+psycopg://solisa:solisa@postgres:5432/solisa
JWT_SECRET=change-me
JWT_ISSUER=solisa
JWT_AUDIENCE=solisa-mobile
ACCESS_TOKEN_MINUTES=15
REFRESH_TOKEN_DAYS=30
OTP_PROVIDER=mock
FIREBASE_ENABLED=false
LOG_LEVEL=INFO
```

---

# 4. Lancer avec Docker Compose

```bash
docker compose up -d --build
```

Services attendus :

- API
- PostgreSQL
- Admin web
- Nginx
- Redis optionnel

---

# 5. Appliquer les migrations

```bash
docker compose exec api alembic upgrade head
```

---

# 6. Créer le premier super administrateur

Commande recommandée :

```bash
docker compose exec api python -m app.scripts.create_superadmin
```

Le script doit demander :

- e-mail ;
- nom ;
- mot de passe ;
- confirmation.

---

# 7. Vérifier le backend

```bash
curl http://localhost:8000/health/live
curl http://localhost:8000/health/ready
```

Documentation locale :

```text
http://localhost:8000/docs
```

---

# 8. Installation backend hors Docker

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

---

# 9. Installation mobile

```bash
cd mobile
flutter pub get
flutter run
```

Créer la configuration d’environnement selon le mécanisme choisi.

Exemple :

```text
API_BASE_URL=http://10.0.2.2:8000/api/v1
```

Pour Android Emulator, `10.0.2.2` pointe vers la machine hôte.

---

# 10. Installation admin

```bash
cd admin
npm install
npm run dev
```

Configuration :

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
```

---

# 11. Firebase

Pour activer les notifications :

- créer le projet Firebase ;
- enregistrer Android et iOS ;
- ajouter les fichiers de configuration ;
- créer les credentials serveur ;
- stocker les secrets hors Git ;
- activer `FIREBASE_ENABLED=true`.

---

# 12. OTP local

En environnement local, utiliser un provider mock.

Exemple :

- code fixe `123456` ;
- uniquement en local ;
- impossible en production.

---

# 13. Commandes utiles

```bash
docker compose logs -f api
docker compose restart api
docker compose down
docker compose down -v
```

Backend :

```bash
ruff check .
mypy app
pytest
```

Mobile :

```bash
flutter analyze
flutter test
```

Admin :

```bash
npm run lint
npm test
npm run build
```

---

# 14. Résolution de problèmes

## Port PostgreSQL occupé

Modifier le port exposé dans Compose ou arrêter le service local.

## API inaccessible depuis Android Emulator

Utiliser `10.0.2.2` au lieu de `localhost`.

## Migrations en échec

Vérifier `DATABASE_URL`, l’état PostgreSQL et l’ordre des migrations.

## Notifications non reçues

Vérifier :

- token appareil ;
- configuration Firebase ;
- permissions système ;
- logs backend.

---

# 15. Vérification finale

L’installation locale est valide si :

- la base démarre ;
- les migrations passent ;
- l’API répond ;
- l’admin se connecte ;
- l’application mobile affiche l’accueil ;
- une question peut être créée ;
- la question apparaît dans le portail admin.
