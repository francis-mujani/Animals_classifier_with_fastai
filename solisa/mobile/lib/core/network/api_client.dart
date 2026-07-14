import 'package:dio/dio.dart';

import '../config/app_config.dart';
import '../storage/secure_token_storage.dart';
import 'auth_interceptor.dart';

class ApiClient {
  ApiClient({required SecureTokenStorage storage, required Future<void> Function() onSessionExpired}) {
    dio = Dio(
      BaseOptions(
        baseUrl: AppConfig.apiBaseUrl,
        connectTimeout: const Duration(seconds: 10),
        receiveTimeout: const Duration(seconds: 10),
      ),
    );
    dio.interceptors.add(AuthInterceptor(storage: storage, onSessionExpired: onSessionExpired));
  }

  late final Dio dio;
}
