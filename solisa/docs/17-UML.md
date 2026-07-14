# 17 - UML.md

# Diagrammes UML — SOLISA FATSHI

## 1. Diagramme de cas d’utilisation

```mermaid
flowchart LR
    Citizen[Citoyen]
    Moderator[Modérateur]
    Admin[Administrateur]
    SuperAdmin[Super administrateur]

    Citizen --> UC1[Se connecter]
    Citizen --> UC2[Poser une question]
    Citizen --> UC3[Soutenir une question]
    Citizen --> UC4[Consulter une réponse]
    Citizen --> UC5[Voir son historique]

    Moderator --> UC6[Modérer une question]
    Moderator --> UC7[Traiter un signalement]

    Admin --> UC8[Rédiger une réponse]
    Admin --> UC9[Publier une réponse]
    Admin --> UC10[Gérer les catégories]

    SuperAdmin --> UC11[Gérer les comptes administratifs]
    SuperAdmin --> UC12[Consulter les journaux d'audit]
```

---

# 2. Diagramme de séquence — création d’une question

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant M as App Mobile
    participant A as API FastAPI
    participant D as PostgreSQL
    participant N as Notification Service

    U->>M: Saisit une question
    M->>A: POST /questions
    A->>A: Valide les données
    A->>D: Enregistre PENDING_REVIEW
    D-->>A: Question créée
    A->>N: Crée notification de réception
    A-->>M: 201 Created
    M-->>U: Confirmation
```

---

# 3. Diagramme de séquence — publication d’une réponse

```mermaid
sequenceDiagram
    participant ADM as Administrateur
    participant P as Portail Admin
    participant A as API
    participant D as PostgreSQL
    participant N as Notifications
    participant U as Citoyen

    ADM->>P: Publie une réponse
    P->>A: POST /admin/responses/{id}/publish
    A->>A: Vérifie les permissions
    A->>D: Publie la réponse
    A->>D: Passe la question à ANSWERED
    A->>N: Envoie une notification
    N-->>U: Push notification
    A-->>P: Publication réussie
```

---

# 4. Diagramme d’état — question

```mermaid
stateDiagram-v2
    [*] --> PENDING_REVIEW
    PENDING_REVIEW --> PUBLISHED
    PENDING_REVIEW --> REJECTED
    PUBLISHED --> UNDER_REVIEW
    UNDER_REVIEW --> ANSWERED
    ANSWERED --> CLOSED
    PUBLISHED --> HIDDEN
    UNDER_REVIEW --> HIDDEN
    REJECTED --> [*]
    CLOSED --> [*]
```

---

# 5. Diagramme de classes simplifié

```mermaid
classDiagram
    class User {
      UUID id
      string phone
      string display_name
      string status
    }

    class Category {
      UUID id
      string name
      bool is_active
    }

    class Question {
      UUID id
      string title
      text content
      string status
      int support_count
    }

    class Support {
      UUID id
      UUID user_id
      UUID question_id
    }

    class Response {
      UUID id
      text content
      string status
    }

    class Notification {
      UUID id
      string type
      bool is_read
    }

    User "1" --> "*" Question
    Category "1" --> "*" Question
    User "1" --> "*" Support
    Question "1" --> "*" Support
    Question "1" --> "0..1" Response
    User "1" --> "*" Notification
```

---

# 6. Diagramme d’activité — modération

```mermaid
flowchart TD
    A[Question reçue] --> B{Conforme ?}
    B -- Non --> C[Rejeter]
    C --> D[Enregistrer motif]
    D --> E[Notifier l'auteur]
    B -- Oui --> F[Approuver]
    F --> G[Publier]
    G --> H[Notifier l'auteur]
```

---

# 7. Diagramme de composants

```mermaid
flowchart LR
    Mobile[Flutter Mobile]
    Admin[Admin Web]
    API[FastAPI API]
    DB[(PostgreSQL)]
    FCM[Firebase Cloud Messaging]
    SMS[OTP Provider]

    Mobile --> API
    Admin --> API
    API --> DB
    API --> FCM
    API --> SMS
```

---

# 8. Diagramme de déploiement

```mermaid
flowchart TB
    Internet --> Nginx
    Nginx --> API1[FastAPI Container]
    Nginx --> AdminWeb[Admin Web]
    API1 --> PostgreSQL[(PostgreSQL)]
    API1 --> Redis[(Redis optional)]
    API1 --> Firebase[Firebase]
```
