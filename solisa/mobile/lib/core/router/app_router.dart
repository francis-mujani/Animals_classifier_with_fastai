import 'package:go_router/go_router.dart';

import '../../features/auth/presentation/otp_verify_screen.dart';
import '../../features/auth/presentation/phone_login_screen.dart';
import '../../features/home/presentation/home_screen.dart';
import '../../features/splash/presentation/splash_screen.dart';

final appRouter = GoRouter(
  initialLocation: '/splash',
  routes: [
    GoRoute(path: '/splash', builder: (context, state) => const SplashScreen()),
    GoRoute(path: '/login', builder: (context, state) => const PhoneLoginScreen()),
    GoRoute(
      path: '/otp',
      builder: (context, state) => OtpVerifyScreen(phone: state.extra as String),
    ),
    GoRoute(path: '/home', builder: (context, state) => const HomeScreen()),
  ],
);
