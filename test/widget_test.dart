import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:tesoro_navigation_app/login_screen.dart';

void main() {
  testWidgets('LoginScreen smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const MaterialApp(home: LoginScreen()));
    expect(find.text('Email'), findsOneWidget);
    expect(find.text('Password'), findsOneWidget);
    expect(find.text('Login'), findsWidgets);
    expect(find.text('Create an account'), findsOneWidget);
  });
}
