# 02 - PRD.md

# Product Requirements Document (PRD)
## Projet : SOLISA FATSHI
Version : 1.0

# 1. Objectif

Construire un MVP permettant aux citoyens congolais de dialoguer avec la Présidence via une application mobile simple, rapide et sécurisée.

# 2. Problème

Aujourd'hui il n'existe pas de canal numérique unique permettant :
- de poser une question,
- de suivre son traitement,
- de consulter les réponses officielles.

# 3. Solution

Une application mobile composée de :
- Authentification OTP
- Création de questions
- Catégories
- Questions populaires
- Soutiens
- Réponses officielles
- Historique personnel
- Notifications

# 4. Personae

## Citoyen
Objectif : faire entendre une préoccupation.

## Administrateur
Objectif : traiter et répondre aux questions.

## Super Administrateur
Objectif : administrer la plateforme.

# 5. Parcours utilisateur

1. Connexion par téléphone.
2. Validation OTP.
3. Arrivée sur l'accueil.
4. Création d'une question.
5. Sélection d'une catégorie.
6. Publication.
7. Consultation du statut.
8. Notification lors d'une réponse.

# 6. Fonctionnalités détaillées

## F-001 Authentification
- Numéro de téléphone
- OTP
- Création automatique du compte

Critères d'acceptation :
- OTP valide obligatoire.
- Session persistante.

## F-002 Poser une question
Champs :
- Titre
- Description
- Catégorie

Statut initial : EN_ATTENTE.

## F-003 Questions populaires
Tri par :
- nombre de soutiens
- date

## F-004 Soutenir une question
- Un seul soutien par utilisateur.

## F-005 Réponses
Affichage des réponses officielles publiées.

## F-006 Historique
Liste des questions de l'utilisateur avec leur statut.

# 7. Règles métier

RM-001 : un utilisateur ne peut soutenir qu'une fois une question.

RM-002 : une réponse ne peut être publiée que par un administrateur.

RM-003 : une question supprimée n'est plus visible publiquement.

# 8. Exigences non fonctionnelles

- Temps de réponse API < 500 ms.
- Disponibilité cible : 99 %.
- API sécurisée par JWT.
- Chiffrement HTTPS.

# 9. MVP

Inclus :
- Flutter
- FastAPI
- PostgreSQL
- Firebase Push

Exclus :
- IA
- WhatsApp
- SMS
- USSD
- Voix

# 10. KPI

- Utilisateurs inscrits
- Questions créées
- Réponses publiées
- Temps moyen de réponse
- Taux d'utilisateurs actifs

Fin du document.
