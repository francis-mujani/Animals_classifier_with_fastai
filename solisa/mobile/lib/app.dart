import 'package:flutter/material.dart';

import 'core/router/app_router.dart';

class SolisaApp extends StatelessWidget {
  const SolisaApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      title: 'SOLISA FATSHI',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorSchemeSeed: const Color(0xFF14532D),
        useMaterial3: true,
      ),
      routerConfig: appRouter,
    );
  }
}
