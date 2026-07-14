class AppConfig {
  const AppConfig._();

  /// Passer --dart-define=API_BASE_URL=... au build pour surcharger.
  /// Par défaut : 10.0.2.2 pointe vers l'hôte depuis l'émulateur Android.
  static const String apiBaseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://10.0.2.2:8000/api/v1',
  );
}
