from render_table_images import render_table

def main():
    testing_headers = ["Test", "Expected Result", "Pass/Fail"]
    testing_widths = [430, 680, 170]
    testing_rows = [
        ["Register a valid account.", "Account is created and Dashboard opens.", "______"],
        ["Register an existing email.", "Registration error appears.", "______"],
        ["Submit mismatched passwords.", "Form blocks registration.", "Pass"],
        ["Log in with incorrect credentials.", "Login error appears.", "______"],
        ["Log in with valid credentials.", "Correct account opens.", "______"],
        ["Open all four navigation destinations.", "Each page works.", "Pass"],
        ["Perform student CRUD.", "Changes appear in Firestore.", "______"],
        ["Sign in as another account.", "Student lists remain separate.", "______"],
        ["Upload an image.", "Cloudinary image and Firestore metadata exist.", "______"],
        ["Use the uploaded URL in Social.", "Post displays the image and account email.", "______"],
        ["Log out.", "Login appears.", "______"],
        ["Sign back in.", "Account's saved student records remain.", "______"],
    ]

    guide_headers = ["No.", "Guide Question", "Answer"]
    guide_widths = [70, 420, 790]
    guide_rows = [
        [
            "1",
            "How does Firebase Authentication differ from DemoAuth?",
            "DemoAuth stored a single account and username only in local app memory, so data disappeared on restart and did not verify real accounts. Firebase Authentication manages real email/password accounts securely on Google's servers, maintains persistent sessions, and assigns each user a unique UID."
        ],
        [
            "2",
            "Why is a UID used to organize records?",
            "A Firebase UID (User ID) is a unique, immutable identifier assigned to each registered account. Organizing Firestore collections under users/{uid}/students and users/{uid}/uploads guarantees that every user's data is isolated even if emails or display names change."
        ],
        [
            "3",
            "What is the purpose of AuthGate?",
            "AuthGate listens to FirebaseAuth.instance.authStateChanges() and automatically switches between LoginScreen and MainScreen based on the active authentication state. It also blocks previous anonymous sessions (user.isAnonymous) and keys MainScreen with ValueKey(user.uid) so switching accounts creates a clean session."
        ],
        [
            "4",
            "How do Firestore rules separate the records of different accounts?",
            "The ownsAccount(userId) security rule checks that request.auth != null, the caller is not anonymous, and request.auth.uid matches the {userId} segment in the document path. Firestore enforces this server-side on every read, create, update, and delete request so one user can never access another user's records."
        ],
        [
            "5",
            "Why are the image file and its metadata stored in different services?",
            "Cloudinary specializes in hosting, optimizing, and serving binary image assets via fast HTTPS URLs, while Cloud Firestore is optimized for lightweight structured JSON documents. Storing the image in Cloudinary and saving only its secure_url, publicId, and timestamp under users/{uid}/uploads keeps Firestore fast and properly organized."
        ],
    ]

    img_testing = render_table(
        title="Activity 11: Integrated Authentication Testing Table",
        subtitle="Verification checks for Firebase Email/Password Auth, UID CRUD, and Cloudinary Metadata",
        headers=testing_headers,
        col_widths=testing_widths,
        rows=testing_rows,
        output_path="act11_testing_table.png",
        is_tracing=False,
    )
    img_testing.save("screenshots/act11_testing_table.png", "PNG", quality=95)

    img_guide = render_table(
        title="Activity 11: Guide Questions & Answers",
        subtitle="Technical explanations for Firebase Auth, AuthGate, UID isolation, and Firestore rules",
        headers=guide_headers,
        col_widths=guide_widths,
        rows=guide_rows,
        output_path="act11_guide_questions_table.png",
        is_tracing=False,
    )
    img_guide.save("screenshots/act11_guide_questions_table.png", "PNG", quality=95)

if __name__ == "__main__":
    main()
