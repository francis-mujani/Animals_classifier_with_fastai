import '../../../core/storage/secure_token_storage.dart';
import 'auth_api.dart';

class AuthRepository {
  AuthRepository({required AuthApi api, required SecureTokenStorage storage})
      : _api = api,
        _storage = storage;

  final AuthApi _api;
  final SecureTokenStorage _storage;

  Future<int> requestOtp(String phone) => _api.requestOtp(phone);

  Future<void> verifyOtp({required String phone, required String code}) async {
    final tokens = await _api.verifyOtp(phone: phone, code: code);
    await _storage.saveTokens(accessToken: tokens.accessToken, refreshToken: tokens.refreshToken);
  }

  Future<bool> hasActiveSession() async {
    final token = await _storage.readAccessToken();
    return token != null;
  }

  Future<void> logout() async {
    final refreshToken = await _storage.readRefreshToken();
    if (refreshToken != null) {
      await _api.logout(refreshToken);
    }
    await _storage.clear();
  }
}
