import 'package:dio/dio.dart';

import '../../../core/network/api_exception.dart';
import '../domain/token_pair.dart';

class AuthApi {
  AuthApi(this._dio);

  final Dio _dio;

  Future<int> requestOtp(String phone) async {
    try {
      final response = await _dio.post('/auth/request-otp', data: {'phone': phone});
      return response.data['expires_in_minutes'] as int;
    } on DioException catch (e) {
      throw ApiException.fromDioError(e);
    }
  }

  Future<TokenPair> verifyOtp({required String phone, required String code}) async {
    try {
      final response = await _dio.post('/auth/verify-otp', data: {'phone': phone, 'code': code});
      return TokenPair.fromJson(response.data as Map<String, dynamic>);
    } on DioException catch (e) {
      throw ApiException.fromDioError(e);
    }
  }

  Future<void> logout(String refreshToken) async {
    try {
      await _dio.post('/auth/logout', data: {'refresh_token': refreshToken});
    } on DioException {
      // Le logout local doit réussir même si l'appel serveur échoue.
    }
  }
}
