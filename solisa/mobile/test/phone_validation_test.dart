import 'package:flutter_test/flutter_test.dart';

bool isValidPhone(String value) => value.trim().length >= 8;

void main() {
  group('validation téléphone', () {
    test('rejette un numéro trop court', () {
      expect(isValidPhone('123'), isFalse);
    });

    test('accepte un numéro complet', () {
      expect(isValidPhone('+243900000000'), isTrue);
    });
  });
}
