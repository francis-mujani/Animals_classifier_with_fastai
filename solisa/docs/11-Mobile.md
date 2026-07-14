# Mobile Architecture

Framework : Flutter

## Structure

lib/
 core/
 features/
 shared/
 services/
 widgets/

## Fonctionnalités
- Auth OTP
- Accueil
- Questions
- Réponses
- Historique
- Profil

## Navigation
Splash
-> Login
-> Home
-> Question
-> History
-> Profile

## Gestion d'état
Riverpod recommandé.

## Réseau
Dio + Interceptors JWT.

## Notifications
Firebase Cloud Messaging.

## Stockage local
flutter_secure_storage
