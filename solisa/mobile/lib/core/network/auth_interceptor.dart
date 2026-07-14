import 'package:dio/dio.dart';

import '../config/app_config.dart';
import '../storage/secure_token_storage.dart';

/// Attache le JWT d'accès à chaque requête et tente un rafraîchissement
/// automatique une fois en cas de 401, avant de forcer une reconnexion.
class AuthInterceptor extends Interceptor {
  AuthInterceptor({required this.storage, required this.onSessionExpired})
      : _refreshDio = Dio(BaseOptions(baseUrl: AppConfig.apiBaseUrl));

  final SecureTokenStorage storage;
  final Future<void> Function() onSessionExpired;
  final Dio _refreshDio;

  bool _isRefreshing = false;

  @override
  Future<void> onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final token = await storage.readAccessToken();
    if (token != null) {
      options.headers['Authorization'] = 'Bearer $token';
    }
    handler.next(options);
  }

  @override
  Future<void> onError(DioException err, ErrorInterceptorHandler handler) async {
    final isUnauthorized = err.response?.statusCode == 401;
    final isRefreshCall = err.requestOptions.path.contains('/auth/refresh');

    if (!isUnauthorized || isRefreshCall || _isRefreshing) {
      handler.next(err);
      return;
    }

    _isRefreshing = true;
    try {
      final refreshToken = await storage.readRefreshToken();
      if (refreshToken == null) {
        await onSessionExpired();
        handler.next(err);
        return;
      }

      final response = await _refreshDio.post(
        '/auth/refresh',
        data: {'refresh_token': refreshToken},
      );
      final newAccess = response.data['access_token'] as String;
      final newRefresh = response.data['refresh_token'] as String;
      await storage.saveTokens(accessToken: newAccess, refreshToken: newRefresh);

      final retryOptions = err.requestOptions;
      retryOptions.headers['Authorization'] = 'Bearer $newAccess';
      final retryResponse = await _refreshDio.fetch(retryOptions);
      handler.resolve(retryResponse);
    } on DioException {
      await onSessionExpired();
      handler.next(err);
    } finally {
      _isRefreshing = false;
    }
  }
}
