import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:tesoro_navigation_app/login_screen.dart';
import 'package:tesoro_navigation_app/main_screen.dart';
import 'package:tesoro_navigation_app/register_screen.dart';

class FakeUser extends Fake implements User {
  @override
  final String uid;

  @override
  final String? email;

  @override
  final bool isAnonymous;

  FakeUser({
    this.uid = 'uid_account_a_12345',
    this.email = 'student.a@umindanao.edu.ph',
    this.isAnonymous = false,
  });
}

void main() {
  testWidgets('LoginScreen displays Email, Password, validation, and navigates to RegisterScreen', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: LoginScreen()));
    await tester.pumpAndSettle();

    // Submit empty login fields
    await tester.tap(find.widgetWithText(ElevatedButton, 'Login'));
    await tester.pumpAndSettle();

    expect(find.text('Enter your email address.'), findsOneWidget);
    expect(find.text('Enter your password.'), findsOneWidget);

    // Navigate to RegisterScreen
    await tester.tap(find.text('Create an account'));
    await tester.pumpAndSettle();
    expect(find.byType(RegisterScreen), findsOneWidget);
  });

  testWidgets('RegisterScreen validates email, password length, and mismatched passwords', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: RegisterScreen()));
    await tester.pumpAndSettle();

    final inputs = find.byType(TextFormField);
    await tester.enterText(inputs.at(0), 'invalid-email');
    await tester.enterText(inputs.at(1), '123');
    await tester.enterText(inputs.at(2), '456');
    await tester.tap(find.widgetWithText(ElevatedButton, 'Register'));
    await tester.pumpAndSettle();

    expect(find.text('Enter a valid email address.'), findsOneWidget);
    expect(find.text('Use at least 6 characters.'), findsOneWidget);
    expect(find.text('Passwords do not match.'), findsOneWidget);
  });

  testWidgets('MainScreen displays signed-in email on Dashboard, preserves Calculator and Social state, and shows email & UID on Profile', (tester) async {
    tester.view.physicalSize = const Size(800, 1600);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(() {
      tester.view.resetPhysicalSize();
      tester.view.resetDevicePixelRatio();
    });

    final user = FakeUser(
      uid: 'uid_account_a_12345',
      email: 'student.a@umindanao.edu.ph',
    );

    await tester.pumpWidget(MaterialApp(home: MainScreen(user: user)));
    await tester.pumpAndSettle();

    // Dashboard shows signed-in email and module buttons
    expect(find.text('Welcome, student.a@umindanao.edu.ph!'), findsOneWidget);
    expect(find.text('Manage Student Records'), findsOneWidget);
    expect(find.text('Upload Image'), findsOneWidget);

    // Switch to Calculator tab (index 1)
    await tester.tap(find.byType(NavigationDestination).at(1));
    await tester.pumpAndSettle();

    final calcInputs = find.byType(TextField);
    await tester.enterText(calcInputs.at(0), '10');
    await tester.enterText(calcInputs.at(1), '5');
    await tester.tap(find.widgetWithText(ElevatedButton, '+'));
    await tester.pumpAndSettle();
    expect(find.text('15.0'), findsOneWidget);

    // Switch to Social tab (index 2)
    await tester.tap(find.byType(NavigationDestination).at(2));
    await tester.pumpAndSettle();

    await tester.tap(find.byType(FloatingActionButton));
    await tester.pumpAndSettle();

    await tester.enterText(find.widgetWithText(TextField, 'Caption'), 'Account A post!');
    await tester.enterText(find.widgetWithText(TextField, 'Image URL'), 'https://picsum.photos/id/20/600/400');
    await tester.tap(find.text('Submit Post'));
    await tester.pumpAndSettle();

    expect(find.text('Account A post!'), findsOneWidget);
    expect(find.text('student.a@umindanao.edu.ph'), findsWidgets);

    // Like and comment
    await tester.tap(find.widgetWithText(TextButton, 'Like').first);
    await tester.pumpAndSettle();
    await tester.enterText(find.byType(TextField).first, 'Nice post!');
    await tester.tap(find.byIcon(Icons.send).first);
    await tester.pumpAndSettle();

    expect(find.text('Liked'), findsOneWidget);
    expect(find.text('Nice post!'), findsOneWidget);

    // Switch to Profile tab (index 3)
    await tester.tap(find.byType(NavigationDestination).at(3));
    await tester.pumpAndSettle();

    expect(find.text('student.a@umindanao.edu.ph'), findsWidgets);
    expect(find.text('uid_account_a_12345'), findsOneWidget);
    expect(find.widgetWithText(ElevatedButton, 'Logout'), findsOneWidget);

    // Switch back to Calculator and Social to confirm state preservation
    await tester.tap(find.byType(NavigationDestination).at(1));
    await tester.pumpAndSettle();
    expect(find.text('15.0'), findsOneWidget);

    await tester.tap(find.byType(NavigationDestination).at(2));
    await tester.pumpAndSettle();
    expect(find.text('Liked'), findsOneWidget);
    expect(find.text('Nice post!'), findsOneWidget);
  });

  testWidgets('Cloudinary Image Upload page opens from Dashboard and disables Upload when no image is selected', (tester) async {
    tester.view.physicalSize = const Size(800, 1600);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(() {
      tester.view.resetPhysicalSize();
      tester.view.resetDevicePixelRatio();
    });

    final user = FakeUser();
    await tester.pumpWidget(MaterialApp(home: MainScreen(user: user)));
    await tester.pumpAndSettle();

    // Tap Upload Image on Dashboard
    await tester.tap(find.widgetWithText(ElevatedButton, 'Upload Image'));
    await tester.pumpAndSettle();

    expect(find.text('Cloudinary Image Upload'), findsOneWidget);
    expect(find.text('Select Image'), findsOneWidget);
    expect(find.text('No image selected'), findsOneWidget);

    // Upload Image button should be disabled when no image is selected
    final uploadButton = tester.widget<ElevatedButton>(
      find.widgetWithText(ElevatedButton, 'Upload Image'),
    );
    expect(uploadButton.onPressed, isNull);
  });
}
