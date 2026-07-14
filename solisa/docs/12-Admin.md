# 12 - Admin.md

# Portail d’administration — SOLISA FATSHI

## 1. Objectif

Le portail d’administration permet aux équipes habilitées de gérer les questions citoyennes, la modération, les réponses officielles, les catégories, les utilisateurs administratifs et les indicateurs opérationnels.

Le portail est une application web distincte de l’application mobile citoyenne, mais consomme la même API FastAPI.

---

# 2. Rôles administratifs

## 2.1 Modérateur

Peut :

- consulter les questions en attente ;
- approuver une question ;
- rejeter une question ;
- masquer une question ;
- traiter les signalements ;
- ajouter un motif de modération.

Ne peut pas :

- gérer les comptes administratifs ;
- modifier la configuration générale ;
- publier une réponse officielle si ce droit n’est pas accordé.

## 2.2 Administrateur

Peut :

- réaliser toutes les actions d’un modérateur ;
- créer un brouillon de réponse ;
- soumettre une réponse à validation ;
- publier une réponse selon ses permissions ;
- consulter les statistiques ;
- gérer les catégories.

## 2.3 Super administrateur

Peut :

- créer, modifier, suspendre et supprimer logiquement un compte administrateur ;
- attribuer ou retirer des rôles ;
- consulter les journaux d’audit ;
- révoquer les sessions ;
- gérer les paramètres critiques ;
- superviser l’ensemble des données.

---

# 3. Écrans du portail

## 3.1 Connexion

Composants :

- adresse e-mail ou identifiant administrateur ;
- mot de passe ;
- second facteur d’authentification ;
- bouton de connexion ;
- lien de récupération d’accès.

Règles :

- MFA obligatoire ;
- limitation des tentatives ;
- blocage temporaire après plusieurs échecs ;
- journalisation des connexions.

## 3.2 Tableau de bord

Indicateurs minimum :

- questions en attente ;
- questions publiées ;
- questions en analyse ;
- questions répondues ;
- questions rejetées ;
- délai moyen de première prise en charge ;
- délai moyen de réponse ;
- volume par catégorie ;
- volume par jour ;
- nombre de signalements ouverts.

## 3.3 File de modération

Colonnes :

- identifiant ;
- titre ;
- catégorie ;
- date de soumission ;
- auteur masqué ;
- statut ;
- priorité ;
- nombre de signalements.

Actions :

- ouvrir ;
- approuver ;
- rejeter ;
- masquer ;
- ajouter une note interne.

## 3.4 Détail d’une question

Informations :

- contenu intégral ;
- catégorie ;
- auteur ;
- date ;
- historique des statuts ;
- nombre de soutiens ;
- signalements ;
- réponse liée ;
- journal d’actions.

## 3.5 Éditeur de réponse

Fonctions :

- créer un brouillon ;
- sauvegarder ;
- prévisualiser ;
- soumettre à validation ;
- publier ;
- archiver ;
- consulter l’historique des modifications.

## 3.6 Gestion des catégories

Actions :

- créer ;
- renommer ;
- modifier l’ordre ;
- activer ;
- désactiver.

## 3.7 Gestion des administrateurs

Actions réservées au super administrateur :

- créer un compte ;
- attribuer un rôle ;
- suspendre ;
- réactiver ;
- révoquer toutes les sessions ;
- forcer la réinitialisation du mot de passe.

## 3.8 Journaux d’audit

Filtres :

- utilisateur ;
- action ;
- entité ;
- date ;
- adresse IP ;
- résultat.

---

# 4. Workflow administratif

```text
Question soumise
    |
    v
PENDING_REVIEW
    |
    +--> Rejetée -> REJECTED
    |
    +--> Approuvée -> PUBLISHED
                         |
                         v
                    UNDER_REVIEW
                         |
                         v
                    Réponse brouillon
                         |
                         v
                  Validation interne
                         |
                         v
                     PUBLISHED
                         |
                         v
                      ANSWERED
```

---

# 5. Exigences fonctionnelles

- Toute décision de modération doit comporter un motif.
- Toute publication de réponse doit enregistrer l’auteur et la date.
- Une réponse publiée ne peut pas être remplacée sans historique.
- Les actions sensibles doivent créer une entrée d’audit.
- Les listes doivent être paginées.
- Les filtres doivent être combinables.
- Les droits doivent être vérifiés côté backend.

---

# 6. Exigences UX

- Interface dense mais lisible.
- Actions critiques accompagnées d’une confirmation.
- Différenciation visuelle claire des statuts.
- Aucun bouton d’action non autorisé ne doit être affiché.
- Les erreurs doivent expliquer l’action corrective attendue.
- Les modifications non sauvegardées doivent déclencher un avertissement.

---

# 7. Endpoints principaux

- `POST /api/v1/admin/auth/login`
- `POST /api/v1/admin/auth/mfa/verify`
- `GET /api/v1/admin/dashboard`
- `GET /api/v1/admin/questions`
- `GET /api/v1/admin/questions/{id}`
- `POST /api/v1/admin/questions/{id}/approve`
- `POST /api/v1/admin/questions/{id}/reject`
- `POST /api/v1/admin/questions/{id}/hide`
- `POST /api/v1/admin/questions/{id}/responses`
- `POST /api/v1/admin/responses/{id}/submit`
- `POST /api/v1/admin/responses/{id}/publish`
- `GET /api/v1/admin/audit-logs`
- `GET /api/v1/admin/users`
- `POST /api/v1/admin/users`
- `PATCH /api/v1/admin/users/{id}`

---

# 8. Critères d’acceptation

Le portail est validé lorsque :

- un modérateur peut traiter une question ;
- un administrateur peut publier une réponse ;
- un super administrateur peut gérer les comptes ;
- toutes les opérations sont auditées ;
- les permissions sont correctement appliquées ;
- les tableaux de bord affichent des données cohérentes.
