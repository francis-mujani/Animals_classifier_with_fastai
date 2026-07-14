# Functional Specifications

## Objectif
Décrire précisément le comportement attendu de chaque fonctionnalité du MVP.

## Modules
### Authentification
- Connexion par OTP
- Création automatique du compte si première connexion
- Déconnexion

### Questions
- Création
- Validation des champs
- Modification interdite après publication
- Statuts : EN_ATTENTE, PUBLIEE, EN_ANALYSE, REPONDUE, FERMEE

### Soutiens
- Un seul soutien par utilisateur
- Compteur mis à jour en temps réel

### Réponses
- Créées par un administrateur
- Publication manuelle
- Notification automatique

### Notifications
- Nouvelle réponse
- Changement de statut
- Message système

## Critères d'acceptation
- Chaque fonctionnalité possède des validations serveur.
- Toutes les erreurs sont explicites.
- Les opérations sont journalisées.
