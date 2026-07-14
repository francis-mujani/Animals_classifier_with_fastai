import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../core/network/api_client.dart';
import '../../../core/providers.dart';
import '../data/auth_api.dart';
import '../data/auth_repository.dart';

enum AuthStatus { unknown, authenticated, unauthenticated }

final apiClientProvider = Provider<ApiClient>((ref) {
  final storage = ref.watch(secureTokenStorageProvider);
  return ApiClient(
    storage: storage,
    onSessionExpired: () async {
      await ref.read(authControllerProvider.notifier).forceLogout();
    },
  );
});

final authApiProvider = Provider<AuthApi>((ref) {
  return AuthApi(ref.watch(apiClientProvider).dio);
});

final authRepositoryProvider = Provider<AuthRepository>((ref) {
  return AuthRepository(
    api: ref.watch(authApiProvider),
    storage: ref.watch(secureTokenStorageProvider),
  );
});

final authControllerProvider = StateNotifierProvider<AuthController, AuthStatus>((ref) {
  return AuthController(ref.watch(authRepositoryProvider));
});

class AuthController extends StateNotifier<AuthStatus> {
  AuthController(this._repository) : super(AuthStatus.unknown);

  final AuthRepository _repository;

  Future<void> bootstrap() async {
    final hasSession = await _repository.hasActiveSession();
    state = hasSession ? AuthStatus.authenticated : AuthStatus.unauthenticated;
  }

  Future<int> requestOtp(String phone) => _repository.requestOtp(phone);

  Future<void> verifyOtp({required String phone, required String code}) async {
    await _repository.verifyOtp(phone: phone, code: code);
    state = AuthStatus.authenticated;
  }

  Future<void> logout() async {
    await _repository.logout();
    state = AuthStatus.unauthenticated;
  }

  /// Appelé par l'intercepteur réseau quand le refresh token n'est plus valide.
  Future<void> forceLogout() async {
    state = AuthStatus.unauthenticated;
  }
}
