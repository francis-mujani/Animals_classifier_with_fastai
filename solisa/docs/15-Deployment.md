# 15 - Deployment.md

# Déploiement — SOLISA FATSHI

## 1. Objectif

Définir une stratégie de déploiement simple pour le MVP, tout en gardant une architecture évolutive.

---

# 2. Environnements

## Local

Utilisé par les développeurs.

Services :

- FastAPI ;
- PostgreSQL ;
- Redis optionnel ;
- portail admin ;
- outils de test.

## Développement

Environnement partagé pour intégration continue.

## Recette

Environnement proche de la production pour validation fonctionnelle.

## Production

Environnement utilisé par les citoyens et les administrateurs.

---

# 3. Architecture MVP

```text
Internet
   |
   v
Nginx / Reverse Proxy
   |
   +--> API FastAPI
   |
   +--> Admin Web
   |
   v
PostgreSQL
```

Notifications :

```text
FastAPI -> Firebase Cloud Messaging
```

---

# 4. Conteneurs

Services Docker recommandés :

- `api`
- `postgres`
- `nginx`
- `admin`
- `worker` si tâches asynchrones
- `redis` si file de tâches

---

# 5. Variables d’environnement

Exemples :

```text
APP_ENV
DATABASE_URL
JWT_SECRET
JWT_ISSUER
JWT_AUDIENCE
OTP_PROVIDER_KEY
FIREBASE_CREDENTIALS
CORS_ORIGINS
LOG_LEVEL
```

Aucune valeur sensible ne doit être versionnée.

---

# 6. Base PostgreSQL

- migrations Alembic ;
- sauvegardes automatiques ;
- utilisateur applicatif dédié ;
- connexions chiffrées ;
- restriction réseau ;
- monitoring des connexions.

---

# 7. Déploiement Cloud MVP

Options possibles :

- Render ;
- Railway ;
- Fly.io ;
- VPS Ubuntu ;
- service managé PostgreSQL.

Recommandation MVP :

- backend sur service conteneurisé ;
- PostgreSQL managé ;
- stockage séparé ;
- domaine HTTPS ;
- monitoring externe.

---

# 8. Déploiement sur VPS Ubuntu

Étapes :

1. provisionner le serveur ;
2. mettre à jour le système ;
3. installer Docker ;
4. configurer le pare-feu ;
5. configurer le domaine ;
6. déployer les conteneurs ;
7. configurer Nginx ;
8. activer TLS ;
9. exécuter les migrations ;
10. créer le premier super administrateur ;
11. lancer les tests de santé.

---

# 9. Health checks

Endpoints :

- `GET /health/live`
- `GET /health/ready`

`live` vérifie que l’application fonctionne.

`ready` vérifie les dépendances critiques, notamment PostgreSQL.

---

# 10. Stratégie de déploiement

Pour le MVP :

- rolling update simple ;
- migration avant bascule ;
- rollback documenté ;
- image Docker immuable ;
- tag de version obligatoire.

---

# 11. Sauvegardes

- sauvegarde quotidienne ;
- conservation multi-génération ;
- chiffrement ;
- test mensuel de restauration ;
- copie hors serveur principal.

---

# 12. Logs et monitoring

Logs :

- format JSON ;
- request ID ;
- niveau configurable ;
- aucun secret ;
- aucune donnée personnelle en clair.

Métriques :

- disponibilité ;
- temps de réponse ;
- taux d’erreur ;
- connexions PostgreSQL ;
- notifications échouées ;
- volume de requêtes.

---

# 13. Déploiement mobile

## Android

- build signé ;
- configuration Firebase ;
- environnement de production ;
- politique de version ;
- publication Play Store.

## iOS

- certificat de signature ;
- configuration Firebase ;
- configuration App Store Connect ;
- publication TestFlight puis App Store.

---

# 14. Rollback

Le rollback doit couvrir :

- version précédente de l’image ;
- migration compatible ;
- sauvegarde base ;
- désactivation temporaire d’une fonctionnalité ;
- retour à une configuration stable.

---

# 15. Séparation des configurations

Chaque environnement dispose de :

- sa base ;
- ses secrets ;
- ses clés Firebase ;
- son domaine ;
- ses logs ;
- ses administrateurs.

---

# 16. Critères d’acceptation

- le backend est accessible en HTTPS ;
- les migrations s’exécutent automatiquement ou de manière contrôlée ;
- les health checks répondent ;
- les sauvegardes sont actives ;
- les secrets ne sont pas dans le dépôt ;
- un rollback est possible ;
- les environnements sont séparés.
