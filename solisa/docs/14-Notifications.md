# 14 - Notifications.md

# Notifications — SOLISA FATSHI

## 1. Objectif

Informer les utilisateurs des événements importants liés à leurs questions, leurs réponses et leur compte.

---

# 2. Canaux du MVP

- notifications push via Firebase Cloud Messaging ;
- centre de notifications dans l’application.

Hors MVP :

- SMS ;
- e-mail ;
- WhatsApp ;
- notifications vocales.

---

# 3. Types de notifications

## Question reçue

Déclencheur : création réussie.

Exemple :

> Votre question a bien été reçue et sera examinée.

## Question publiée

Déclencheur : approbation.

## Question rejetée

Déclencheur : rejet avec motif.

## Question en analyse

Déclencheur : passage à `UNDER_REVIEW`.

## Réponse publiée

Déclencheur : publication d’une réponse officielle.

## Question clôturée

Déclencheur : passage à `CLOSED`.

## Notification système

Exemples :

- maintenance ;
- nouvelle version ;
- information générale.

---

# 4. Modèle de données

```text
notifications
- id UUID
- user_id UUID
- type VARCHAR
- title VARCHAR
- body TEXT
- payload JSONB
- is_read BOOLEAN
- sent_at TIMESTAMP
- read_at TIMESTAMP
- created_at TIMESTAMP
```

---

# 5. Payload recommandé

```json
{
  "notification_id": "uuid",
  "type": "QUESTION_ANSWERED",
  "title": "Une réponse a été publiée",
  "body": "Votre question a reçu une réponse officielle.",
  "data": {
    "question_id": "uuid",
    "screen": "question_detail"
  }
}
```

---

# 6. Workflow

```text
Événement métier
    |
    v
Service notifications
    |
    +--> création en base
    |
    +--> envoi Firebase
    |
    +--> statut d’envoi
```

---

# 7. Exigences fonctionnelles

- Une notification doit être persistée avant envoi.
- Une notification peut être marquée comme lue.
- Le centre de notifications doit être paginé.
- Le clic sur une notification doit ouvrir l’écran concerné.
- Un échec Firebase ne doit pas bloquer la transaction métier principale.
- Les tentatives d’envoi doivent être journalisées.

---

# 8. Gestion des tokens appareils

Table recommandée :

```text
device_tokens
- id UUID
- user_id UUID
- token TEXT UNIQUE
- platform VARCHAR
- is_active BOOLEAN
- last_seen_at TIMESTAMP
- created_at TIMESTAMP
```

Règles :

- un utilisateur peut avoir plusieurs appareils ;
- un token invalide doit être désactivé ;
- le token doit être mis à jour lors du changement Firebase ;
- les tokens ne doivent jamais être exposés publiquement.

---

# 9. Endpoints

- `POST /api/v1/devices/register`
- `DELETE /api/v1/devices/{id}`
- `GET /api/v1/notifications`
- `PATCH /api/v1/notifications/{id}/read`
- `POST /api/v1/notifications/read-all`

---

# 10. Préférences

Dans le MVP, les notifications critiques restent activées.

Évolutions futures :

- choix du canal ;
- choix des catégories ;
- désactivation de certaines notifications non essentielles.

---

# 11. Résilience

- file de tâches asynchrone recommandée ;
- retry exponentiel ;
- nombre maximal de tentatives ;
- dead-letter queue future ;
- métriques d’échec ;
- alerte si taux d’échec élevé.

---

# 12. Critères d’acceptation

- l’utilisateur reçoit une notification après publication d’une réponse ;
- la notification apparaît dans le centre ;
- le lien ouvre le bon écran ;
- un token invalide est désactivé ;
- un échec d’envoi n’empêche pas la publication de la réponse.
