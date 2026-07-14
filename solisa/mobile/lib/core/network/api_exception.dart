import 'package:dio/dio.dart';

/// Traduit l'enveloppe d'erreur standardisée du backend
/// ({"error": {"code", "message", ...}}, cf. 03-SRS.md §13) en exception
/// exploitable côté UI.
class ApiException implements Exception {
  const ApiException({required this.code, required this.message});

  factory ApiException.fromDioError(DioException error) {
    final data = error.response?.data;
    if (data is Map && data['error'] is Map) {
      final errorBody = data['error'] as Map;
      return ApiException(
        code: (errorBody['code'] as String?) ?? 'UNKNOWN_ERROR',
        message: (errorBody['message'] as String?) ?? 'Une erreur est survenue.',
      );
    }
    return const ApiException(code: 'NETWORK_ERROR', message: 'Connexion impossible. Vérifiez votre réseau.');
  }

  final String code;
  final String message;
}
