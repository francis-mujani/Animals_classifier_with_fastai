# SOLISA FATSHI — Mobile (Flutter)

## État de ce scaffold

Ce code a été écrit **sans SDK Flutter/Dart disponible dans l'environnement
de développement** (pas de `flutter`, pas de `dart` en CLI ici). Il n'a donc
pas pu être compilé, analysé (`flutter analyze`) ni testé (`flutter test`)
avant commit. Vérification faite uniquement à la lecture + équilibrage
basique des accolades/parenthèses.

## À faire avant la première exécution

```bash
cd mobile
flutter create --project-name solisa_fatshi --org com.solisa .
```

Cette commande génère les dossiers `android/` et `ios/` manquants (config
native, Gradle, Info.plist) sans écraser `lib/` ni `pubspec.yaml` existants.

Puis :

```bash
flutter pub get
flutter analyze
flutter test
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000/api/v1
```

## Structure

```
lib/
├── core/         # config, network (Dio + intercepteur JWT), storage, router
├── shared/       # widgets réutilisables (vide pour l'instant)
├── features/
│   ├── splash/   # écran de démarrage, vérifie la session existante
│   ├── auth/     # connexion par téléphone + OTP (Riverpod)
│   └── home/     # écran d'accueil (placeholder, Phase 2 ajoutera les questions)
└── app.dart / main.dart
```

## Ce qui est implémenté (Phase 1)

- Navigation Splash → Login (téléphone) → OTP → Home (GoRouter).
- Appel réel à l'API backend (`/api/v1/auth/request-otp`, `/verify-otp`,
  `/refresh`, `/logout`).
- Stockage des tokens dans `flutter_secure_storage`.
- Intercepteur Dio : attache le JWT, tente un rafraîchissement automatique
  sur 401, déconnecte si le refresh échoue.
- Gestion d'erreurs basée sur l'enveloppe standardisée du backend
  (`{"error": {"code", "message"}}`).

## Hors scope Phase 1

Poser une question, catégories, soutiens, réponses, notifications :
prévus en Phase 2/3 selon 19-Roadmap.md.
