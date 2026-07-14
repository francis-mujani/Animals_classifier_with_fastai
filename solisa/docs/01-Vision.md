# 01 - Vision.md

# SOLISA FATSHI – Vision Produit

## Version
1.0

## Objectif

Développer une application mobile simple permettant aux citoyens de la République Démocratique du Congo de transmettre leurs préoccupations à la Présidence et de consulter les réponses officielles.

Le MVP doit être volontairement simple afin de valider l'intérêt du public avant d'étendre la plateforme.

---

# Vision

Créer la plateforme de dialogue citoyen la plus simple, la plus transparente et la plus accessible de RDC.

---

# Mission

Permettre à chaque citoyen de :

- Poser une question.
- Soutenir une question existante.
- Suivre l'état de sa demande.
- Consulter les réponses officielles.

---

# Objectifs métier

- Faciliter le dialogue entre les citoyens et les institutions.
- Réduire les doublons grâce au système de soutien.
- Donner de la visibilité aux préoccupations prioritaires.
- Centraliser les demandes dans une plateforme unique.

---

# Utilisateurs

## Citoyen

Fonctions :
- Créer un compte.
- Poser une question.
- Consulter les réponses.
- Soutenir une question.

## Administrateur

Fonctions :
- Lire les questions.
- Changer leur statut.
- Publier une réponse.
- Modérer les contenus.

## Super Administrateur

Fonctions :
- Gérer les administrateurs.
- Gérer les catégories.
- Superviser la plateforme.

---

# Fonctionnalités du MVP

1. Authentification OTP.
2. Gestion du profil.
3. Création d'une question.
4. Catégorisation.
5. Liste des questions populaires.
6. Soutien d'une question.
7. Consultation des réponses.
8. Historique personnel.
9. Notifications.

---

# Hors périmètre MVP

- Intelligence artificielle
- WhatsApp
- SMS
- USSD
- Messages vocaux
- Traduction automatique
- Pétitions
- Tableau de bord ministériel

Ces fonctionnalités seront intégrées dans les versions futures.

---

# Indicateurs de réussite

- Nombre d'utilisateurs inscrits.
- Nombre de questions publiées.
- Nombre de soutiens.
- Délai moyen de réponse.
- Taux d'utilisateurs actifs.
- Taux de rétention.

---

# Architecture cible du MVP

Mobile Flutter
        │
 REST API FastAPI
        │
 PostgreSQL
        │
 Interface Web d'administration

---

# Roadmap

## V1
Questions, réponses, soutiens, historique.

## V2
IA, WhatsApp, SMS, voix.

## V3
Ministères, gouverneurs, cartographie, statistiques nationales.

---

# Critères de succès

Le MVP sera considéré comme réussi si :

- les utilisateurs utilisent régulièrement l'application ;
- les questions reçoivent des réponses publiées ;
- les performances restent bonnes avec plusieurs milliers d'utilisateurs.

---
Fin du document.
