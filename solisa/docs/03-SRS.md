# 03 - SRS.md

# Software Requirements Specification (SRS)

## Projet
**SOLISA FATSHI**

## Version
**1.0**

## Statut
Document de référence pour le développement du MVP.

---

# 1. Objet du document

Ce document décrit les exigences fonctionnelles et non fonctionnelles du MVP de Solisa Fatshi.

Il sert de référence commune pour :

- les développeurs mobile ;
- les développeurs backend ;
- les développeurs du portail d'administration ;
- les testeurs ;
- les responsables produit ;
- les administrateurs fonctionnels.

Le document définit ce que le système doit faire, les règles à respecter, les rôles utilisateurs, les états des objets métier, les contrôles attendus et les principales interfaces techniques.

---

# 2. Présentation du système

Solisa Fatshi est une application mobile permettant aux citoyens congolais de :

- créer un compte ;
- poser une question ;
- consulter les questions publiques ;
- soutenir une question existante ;
- consulter les réponses officielles ;
- suivre l'état de leurs propres questions ;
- recevoir des notifications.

Une interface web d'administration permet aux personnes habilitées de :

- consulter les questions ;
- les modérer ;
- modifier leur statut ;
- rédiger une réponse ;
- publier une réponse officielle ;
- gérer les catégories ;
- gérer les utilisateurs administratifs.

---

# 3. Périmètre du MVP

## 3.1 Inclus dans le MVP

- Application mobile Android et iOS.
- Authentification par numéro de téléphone et OTP.
- Gestion minimale du profil.
- Création d'une question.
- Sélection d'une catégorie.
- Consultation des questions publiques.
- Classement des questions populaires.
- Soutien d'une question.
- Consultation des réponses officielles.
- Historique personnel.
- Notifications push.
- Portail d'administration.
- Modération manuelle.
- Journalisation des actions sensibles.
- API REST sécurisée.
- Base PostgreSQL.

## 3.2 Hors périmètre du MVP

- Intelligence artificielle.
- Chatbot.
- Questions vocales.
- Traduction automatique.
- WhatsApp.
- USSD.
- SMS conversationnel.
- Système de pétitions.
- Commentaires publics.
- Vote officiel.
- Cartographie avancée.
- Intégration des ministères.
- Routage automatique vers les administrations.
- Identité numérique nationale.
- Paiements.
- Services administratifs.

---

# 4. Rôles utilisateurs

## 4.1 Citoyen

Le citoyen peut :

- se connecter ;
- gérer son profil ;
- créer une question ;
- consulter les questions publiées ;
- soutenir une question ;
- consulter les réponses ;
- consulter son historique ;
- recevoir des notifications ;
- signaler un contenu inapproprié.

## 4.2 Modérateur

Le modérateur peut :

- consulter les questions en attente ;
- approuver une question ;
- rejeter une question ;
- masquer une question ;
- indiquer un motif de décision ;
- consulter les signalements ;
- appliquer les règles de modération.

## 4.3 Administrateur

L'administrateur peut :

- réaliser toutes les actions d'un modérateur ;
- modifier le statut d'une question ;
- rédiger une réponse ;
- soumettre une réponse à publication ;
- publier une réponse selon ses droits ;
- gérer les catégories ;
- consulter les statistiques opérationnelles.

## 4.4 Super administrateur

Le super administrateur peut :

- gérer les comptes administratifs ;
- attribuer les rôles ;
- désactiver un compte ;
- gérer la configuration générale ;
- consulter les journaux d'audit ;
- révoquer une session ;
- superviser toutes les opérations.

---

# 5. États des principaux objets métier

## 5.1 Statuts d'une question

- `DRAFT` : brouillon local ou serveur.
- `PENDING_REVIEW` : soumise et en attente de modération.
- `PUBLISHED` : visible publiquement.
- `UNDER_REVIEW` : en analyse par l'administration.
- `ANSWERED` : une réponse officielle a été publiée.
- `REJECTED` : refusée avec motif.
- `HIDDEN` : retirée de l'affichage public.
- `CLOSED` : dossier clôturé.
- `DELETED` : suppression logique.

## 5.2 Statuts d'une réponse

- `DRAFT` : brouillon.
- `PENDING_APPROVAL` : en attente de validation.
- `PUBLISHED` : visible par les utilisateurs.
- `REJECTED` : refusée.
- `ARCHIVED` : conservée mais non active.

## 5.3 Statuts d'un utilisateur

- `ACTIVE`
- `SUSPENDED`
- `BLOCKED`
- `DELETED`

---

# 6. Exigences fonctionnelles

# 6.1 Authentification

## FR-AUTH-001 — Demande d'OTP

Le système doit permettre à un utilisateur de saisir un numéro de téléphone et de demander un code OTP.

### Entrées

- indicatif pays ;
- numéro de téléphone.

### Contrôles

- format valide ;
- numéro non vide ;
- limitation du nombre de demandes ;
- protection anti-abus.

### Résultat

- OTP généré ;
- OTP envoyé ;
- date d'expiration enregistrée.

### Erreurs

- numéro invalide ;
- trop de tentatives ;
- service SMS indisponible ;
- utilisateur bloqué.

## FR-AUTH-002 — Vérification d'OTP

Le système doit vérifier le code OTP saisi.

### Règles

- OTP à usage unique ;
- durée de validité configurable ;
- nombre maximal de tentatives ;
- invalidation après succès.

### Résultat

- création du compte si premier accès ;
- ouverture de session ;
- émission d'un access token et d'un refresh token.

## FR-AUTH-003 — Rafraîchissement de session

Le système doit permettre de renouveler un access token valide à partir d'un refresh token non révoqué.

## FR-AUTH-004 — Déconnexion

Le système doit révoquer le refresh token actif lors de la déconnexion.

---

# 6.2 Gestion du profil

## FR-PROFILE-001 — Consulter le profil

Le citoyen doit pouvoir consulter :

- son nom d'affichage ;
- son numéro masqué ;
- sa province ;
- sa ville ;
- sa langue ;
- la date de création du compte.

## FR-PROFILE-002 — Modifier le profil

Le citoyen peut modifier :

- nom d'affichage ;
- province ;
- ville ;
- langue préférée.

Le numéro de téléphone ne peut pas être modifié dans le MVP sans procédure spécifique.

---

# 6.3 Gestion des catégories

## FR-CAT-001 — Lister les catégories actives

L'application doit afficher les catégories actives dans l'ordre défini par l'administration.

## FR-CAT-002 — Gérer les catégories

Un administrateur autorisé peut :

- créer ;
- renommer ;
- réordonner ;
- désactiver ;
- réactiver une catégorie.

Une catégorie utilisée ne doit pas être supprimée physiquement.

---

# 6.4 Création d'une question

## FR-QUESTION-001 — Créer une question

Le citoyen doit pouvoir saisir :

- un titre ;
- une description ;
- une catégorie.

### Contraintes

- titre obligatoire ;
- description obligatoire ;
- catégorie obligatoire ;
- longueur du titre configurable ;
- longueur de la description configurable ;
- contenu texte uniquement dans le MVP.

### Résultat

La question est créée avec le statut `PENDING_REVIEW`.

## FR-QUESTION-002 — Prévisualiser avant envoi

L'utilisateur doit pouvoir relire sa question avant confirmation.

## FR-QUESTION-003 — Annuler avant envoi

L'utilisateur peut revenir à l'écran précédent sans envoyer la question.

## FR-QUESTION-004 — Empêcher les doublons involontaires

Le backend doit utiliser une clé d'idempotence ou un mécanisme équivalent pour éviter la création multiple d'une question lors d'un double clic ou d'un problème réseau.

---

# 6.5 Consultation des questions

## FR-QUESTION-005 — Lister les questions publiées

Le citoyen doit pouvoir consulter une liste paginée des questions publiques.

### Données affichées

- titre ;
- catégorie ;
- extrait ;
- nombre de soutiens ;
- statut public ;
- date de publication ;
- indicateur de réponse.

## FR-QUESTION-006 — Consulter le détail

Le détail doit afficher :

- titre ;
- texte complet ;
- catégorie ;
- nombre de soutiens ;
- réponse officielle si disponible ;
- date de publication ;
- statut ;
- bouton de soutien.

## FR-QUESTION-007 — Questions populaires

Le système doit proposer une vue triée principalement par nombre de soutiens.

Un mécanisme de pondération peut intégrer la récence afin d'éviter qu'une ancienne question reste indéfiniment en tête.

## FR-QUESTION-008 — Recherche

Le MVP doit permettre une recherche textuelle simple sur le titre et le contenu des questions publiées.

## FR-QUESTION-009 — Filtrage

Le citoyen doit pouvoir filtrer par :

- catégorie ;
- statut répondu ou non répondu ;
- période simple.

---

# 6.6 Soutien d'une question

## FR-SUPPORT-001 — Ajouter un soutien

Un citoyen authentifié peut soutenir une question publiée.

## FR-SUPPORT-002 — Unicité

Un citoyen ne peut soutenir une même question qu'une seule fois.

## FR-SUPPORT-003 — Retirer son soutien

Le MVP peut permettre à l'utilisateur de retirer son soutien.

## FR-SUPPORT-004 — Mise à jour du compteur

Le compteur visible doit être mis à jour de manière cohérente après ajout ou retrait.

---

# 6.7 Historique personnel

## FR-HISTORY-001 — Consulter ses questions

Le citoyen doit pouvoir consulter toutes ses questions, y compris celles non publiques.

### Données

- titre ;
- date de création ;
- statut ;
- motif de rejet éventuel ;
- réponse éventuelle.

## FR-HISTORY-002 — Consulter le détail privé

Le citoyen doit pouvoir consulter le détail de sa question et son historique de statut.

---

# 6.8 Réponses officielles

## FR-RESPONSE-001 — Créer un brouillon

Un administrateur autorisé doit pouvoir créer une réponse liée à une question.

## FR-RESPONSE-002 — Modifier un brouillon

Une réponse non publiée peut être modifiée.

## FR-RESPONSE-003 — Publier une réponse

Seul un rôle habilité peut publier une réponse.

La publication doit :

- enregistrer l'auteur ;
- enregistrer la date ;
- changer le statut de la question en `ANSWERED` ;
- déclencher une notification ;
- écrire une entrée d'audit.

## FR-RESPONSE-004 — Afficher l'auteur institutionnel

La réponse doit indiquer clairement l'entité ou l'équipe qui l'a publiée.

## FR-RESPONSE-005 — Corriger une réponse publiée

Une réponse publiée ne doit pas être modifiée silencieusement.

Toute correction doit être historisée.

---

# 6.9 Modération

## FR-MOD-001 — File de modération

Le modérateur doit disposer d'une liste des questions en attente.

## FR-MOD-002 — Approuver

L'approbation rend la question publique et enregistre le modérateur.

## FR-MOD-003 — Rejeter

Le rejet exige un motif.

Le citoyen doit voir un motif compréhensible.

## FR-MOD-004 — Masquer

Une question publiée peut être masquée en cas de violation ultérieure.

## FR-MOD-005 — Signalement citoyen

Un citoyen authentifié peut signaler une question publiée.

Motifs possibles :

- spam ;
- menace ;
- données personnelles ;
- contenu illégal ;
- usurpation ;
- autre.

## FR-MOD-006 — Recours

Le MVP doit au minimum conserver la possibilité technique d'ajouter un recours dans une version ultérieure.

---

# 6.10 Notifications

## FR-NOTIF-001 — Notification de confirmation

Une notification doit confirmer la réception d'une question.

## FR-NOTIF-002 — Notification de statut

Le citoyen doit être informé lorsqu'une question est :

- approuvée ;
- rejetée ;
- mise en analyse ;
- répondue ;
- clôturée.

## FR-NOTIF-003 — Notification de réponse

La publication d'une réponse déclenche une notification push au propriétaire de la question.

## FR-NOTIF-004 — Centre de notifications

L'application doit afficher les notifications reçues avec état lu/non lu.

---

# 6.11 Portail d'administration

## FR-ADMIN-001 — Connexion sécurisée

Les administrateurs doivent utiliser une authentification renforcée.

## FR-ADMIN-002 — Tableau de bord

Le tableau de bord doit afficher au minimum :

- questions en attente ;
- questions publiées ;
- questions répondues ;
- questions rejetées ;
- volume par catégorie ;
- délai moyen de traitement.

## FR-ADMIN-003 — Recherche et filtres

L'administrateur doit pouvoir rechercher et filtrer les questions par :

- statut ;
- catégorie ;
- date ;
- auteur ;
- identifiant.

## FR-ADMIN-004 — Gestion des réponses

L'administrateur doit pouvoir créer, enregistrer et publier une réponse selon ses droits.

## FR-ADMIN-005 — Journal d'activité

Les actions sensibles doivent être consultables par les rôles autorisés.

---

# 7. Règles métier

## BR-001

Un numéro de téléphone ne peut être associé qu'à un seul compte actif.

## BR-002

Un utilisateur ne peut soutenir une question qu'une seule fois.

## BR-003

Seules les questions au statut `PUBLISHED`, `UNDER_REVIEW`, `ANSWERED` ou `CLOSED` peuvent être visibles publiquement.

## BR-004

Une question rejetée reste visible uniquement par son auteur et les administrateurs autorisés.

## BR-005

Toute décision de rejet ou de masquage doit comporter un motif.

## BR-006

Seuls les administrateurs habilités peuvent publier une réponse officielle.

## BR-007

Une réponse publiée doit être historisée et ne peut pas être écrasée sans trace.

## BR-008

Toute action administrative sensible doit être journalisée.

## BR-009

Les suppressions fonctionnelles doivent utiliser une suppression logique lorsque la traçabilité est nécessaire.

## BR-010

L'application ne doit jamais présenter une réponse automatique comme une réponse personnelle du Président.

---

# 8. Exigences non fonctionnelles

## NFR-001 — Performance

- Temps de réponse API cible inférieur à 500 ms pour les opérations courantes hors dépendances externes.
- Pagination obligatoire sur les listes.
- Indexation des colonnes de recherche et de tri.

## NFR-002 — Disponibilité

Disponibilité cible du MVP : 99 % hors maintenance planifiée.

## NFR-003 — Sécurité

- HTTPS obligatoire.
- JWT à durée courte.
- Refresh tokens révocables.
- Hashage des secrets.
- Protection contre les attaques OWASP courantes.
- Rate limiting.
- Journal d'audit.
- Séparation des droits administratifs.

## NFR-004 — Confidentialité

- Minimisation des données collectées.
- Numéro de téléphone non visible publiquement.
- Aucune donnée personnelle sensible dans les listes publiques.
- Accès interne limité selon le rôle.

## NFR-005 — Scalabilité

L'architecture doit pouvoir évoluer horizontalement pour le backend et les workers.

## NFR-006 — Maintenabilité

- Code modulaire.
- Documentation API.
- Tests automatisés.
- Migrations de base de données.
- Variables d'environnement.
- Aucun secret dans le dépôt Git.

## NFR-007 — Compatibilité mobile

- Android prioritaire.
- iOS supporté.
- Interface utilisable sur des écrans de petite taille.
- Gestion des connexions lentes.
- Messages d'erreur compréhensibles.

## NFR-008 — Accessibilité

- Contrastes suffisants.
- Taille de texte adaptable.
- Libellés lisibles.
- Navigation simple.
- Support futur des lecteurs d'écran.

---

# 9. Architecture logique cible

```text
Application Flutter
        |
        | HTTPS / JSON
        v
API Gateway ou Nginx
        |
        v
Backend FastAPI
        |
        +-------------------+
        |                   |
        v                   v
PostgreSQL            Service Notifications
                            |
                            v
                  Firebase Cloud Messaging
```

Le portail d'administration consomme la même API sécurisée avec des endpoints réservés.

---

# 10. Modules backend

- `auth`
- `users`
- `profiles`
- `categories`
- `questions`
- `supports`
- `responses`
- `moderation`
- `notifications`
- `admin`
- `audit`
- `health`

Chaque module doit séparer autant que possible :

- routes ;
- schémas ;
- services ;
- accès aux données ;
- modèles ;
- règles métier.

---

# 11. Endpoints principaux attendus

## Authentification

- `POST /api/v1/auth/request-otp`
- `POST /api/v1/auth/verify-otp`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`

## Profil

- `GET /api/v1/me`
- `PATCH /api/v1/me`

## Catégories

- `GET /api/v1/categories`

## Questions

- `POST /api/v1/questions`
- `GET /api/v1/questions`
- `GET /api/v1/questions/popular`
- `GET /api/v1/questions/{question_id}`
- `GET /api/v1/me/questions`

## Soutiens

- `POST /api/v1/questions/{question_id}/support`
- `DELETE /api/v1/questions/{question_id}/support`

## Notifications

- `GET /api/v1/notifications`
- `PATCH /api/v1/notifications/{notification_id}/read`

## Administration

- `GET /api/v1/admin/questions`
- `POST /api/v1/admin/questions/{question_id}/approve`
- `POST /api/v1/admin/questions/{question_id}/reject`
- `POST /api/v1/admin/questions/{question_id}/hide`
- `POST /api/v1/admin/questions/{question_id}/responses`
- `POST /api/v1/admin/responses/{response_id}/publish`

---

# 12. Entités principales

## User

- id
- phone_number
- display_name
- province
- city
- preferred_language
- status
- created_at
- updated_at

## Category

- id
- name
- slug
- display_order
- is_active
- created_at
- updated_at

## Question

- id
- user_id
- category_id
- title
- content
- status
- moderation_reason
- support_count
- published_at
- created_at
- updated_at
- deleted_at

## Support

- id
- user_id
- question_id
- created_at

Contrainte unique : `(user_id, question_id)`.

## Response

- id
- question_id
- author_user_id
- institution_name
- content
- status
- published_at
- created_at
- updated_at

## Notification

- id
- user_id
- type
- title
- body
- payload
- is_read
- created_at

## AuditLog

- id
- actor_user_id
- action
- entity_type
- entity_id
- old_values
- new_values
- ip_address
- created_at

---

# 13. Cas d'erreur standardisés

Toutes les erreurs API doivent suivre une structure cohérente.

```json
{
  "error": {
    "code": "QUESTION_NOT_FOUND",
    "message": "La question demandée est introuvable.",
    "details": null,
    "request_id": "uuid"
  }
}
```

Codes HTTP principaux :

- `200` succès ;
- `201` ressource créée ;
- `204` succès sans contenu ;
- `400` requête invalide ;
- `401` non authentifié ;
- `403` non autorisé ;
- `404` introuvable ;
- `409` conflit ;
- `422` validation ;
- `429` trop de requêtes ;
- `500` erreur interne.

---

# 14. Critères d'acceptation globaux

Le MVP est considéré fonctionnel lorsque :

1. Un utilisateur peut s'inscrire et se connecter par OTP.
2. Il peut créer une question valide.
3. La question apparaît dans la file de modération.
4. Un modérateur peut l'approuver ou la rejeter.
5. Une question approuvée est visible publiquement.
6. Un autre utilisateur peut la soutenir.
7. Le même utilisateur ne peut pas la soutenir deux fois.
8. Un administrateur peut rédiger et publier une réponse.
9. L'auteur reçoit une notification.
10. L'utilisateur peut consulter la réponse dans son historique.
11. Toutes les actions sensibles sont journalisées.
12. Les données privées ne sont pas exposées publiquement.

---

# 15. Définition de terminé

Une fonctionnalité est considérée terminée lorsque :

- le code est développé ;
- les tests unitaires sont présents ;
- les tests d'intégration critiques passent ;
- les règles métier sont respectées ;
- les erreurs sont gérées ;
- la documentation est mise à jour ;
- la revue de code est validée ;
- la fonctionnalité est testée sur un environnement de recette.

---

# 16. Priorisation

## Priorité P0 — indispensable

- Authentification OTP.
- Création de question.
- Modération.
- Publication de question.
- Soutien.
- Réponse officielle.
- Historique.
- Sécurité de base.

## Priorité P1 — importante

- Notifications push.
- Recherche.
- Filtres.
- Tableau de bord simple.
- Signalement.

## Priorité P2 — amélioration

- Retrait du soutien.
- Statistiques avancées.
- Recours.
- Paramètres détaillés.

---

# 17. Hypothèses

- Le service OTP est disponible.
- Firebase est utilisé pour les notifications push.
- Les administrateurs sont créés manuellement au démarrage.
- Le MVP ne traite pas de documents sensibles.
- Le contenu est modéré manuellement.
- Le lancement initial cible principalement Android.

---

# 18. Dépendances externes

- Fournisseur SMS ou OTP.
- Firebase Cloud Messaging.
- Hébergeur Cloud.
- Service de monitoring.
- Service de stockage de secrets.

---

# 19. Risques principaux

- Spam massif.
- Usurpation de numéro.
- Surcharge de la modération.
- Attentes irréalistes sur les délais de réponse.
- Contenus diffamatoires ou menaçants.
- Perception politique de la plateforme.
- Faible disponibilité des réponses officielles.
- Fuite de données personnelles.

Chaque risque doit être suivi dans un registre de risques séparé.

---

# 20. Références documentaires

- `00-README.md`
- `01-Vision.md`
- `02-PRD.md`
- `04-Functional-Specifications.md`
- `05-User-Stories.md`
- `06-Business-Rules.md`
- `08-Database.md`
- `09-API.md`
- `13-Security.md`
- `22-Testing.md`

---

# Fin du document
