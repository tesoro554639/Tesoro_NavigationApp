from PIL import Image
from render_table_images import render_table

def main():
    testing_headers = ["Test", "Expected Result", "Pass/Fail"]
    testing_widths = [430, 680, 170]
    testing_rows = [
        ["Open Student Records.", "Form and record list appear.", "______"],
        ["Submit empty fields.", "Validation prevents saving.", "______"],
        ["Add a valid record.", "Record appears in the list and Firestore.", "______"],
        ["Edit an existing record.", "Selected values fill the form.", "______"],
        ["Save an update.", "Existing document changes.", "______"],
        ["Cancel editing.", "Form returns to Add Student mode.", "______"],
        ["Cancel deletion.", "Record remains.", "______"],
        ["Confirm deletion.", "Record is removed.", "______"],
        ["Leave and reopen the page.", "Saved records load again.", "______"],
    ]

    guide_headers = ["No.", "Guide Question", "Answer"]
    guide_widths = [70, 420, 790]
    guide_rows = [
        [
            "1",
            "What is the difference between a collection and a document?",
            "In Cloud Firestore, a document is an individual record (such as one student) that holds key-value fields like name and course. A collection (such as students) is a named container that groups related documents together and cannot store raw fields directly."
        ],
        [
            "2",
            "Why do Update and Delete need the document ID?",
            "A student's name can be duplicated or edited, so it cannot uniquely identify a Firestore record. Using the unique document.id with students.doc(id).update(data) and students.doc(id).delete() guarantees the exact intended document is modified or removed without creating extra records."
        ],
        [
            "3",
            "What does snapshots() provide to the application?",
            "Calling students.snapshots() returns a real-time Stream<QuerySnapshot> of the students collection. Paired with StreamBuilder, it pushes updates automatically whenever documents are added, edited, or deleted so the Saved Students list refreshes live."
        ],
        [
            "4",
            "How does input validation prevent incomplete records?",
            "The validateText validator trims whitespace and checks that both Student Name and Course are non-empty and at most 80 characters before saveStudent() runs. This blocks blank or space-only submissions in the UI, matching the Firestore security rules on the server."
        ],
        [
            "5",
            "How does this Firestore application differ from storing records in a Dart list?",
            "A Dart List exists only in volatile memory, so all entries disappear when the app restarts or the browser refreshes. Cloud Firestore persists documents in the cloud under users/{userId}/students/{studentId}, allowing saved records to reload across navigations and sessions."
        ],
    ]

    img_testing = render_table(
        title="Activity 9: Cloud Firestore CRUD Testing Table",
        subtitle="Test cases for Student Records Management (verify each row in Chrome)",
        headers=testing_headers,
        col_widths=testing_widths,
        rows=testing_rows,
        output_path="act9_testing_table.png",
        is_tracing=False,
    )
    img_testing.save("screenshots/act9_testing_table.png", "PNG", quality=95)

    img_guide = render_table(
        title="Activity 9: Guide Questions & Answers",
        subtitle="Cloud Firestore CRUD Operations (2-3 sentences per question)",
        headers=guide_headers,
        col_widths=guide_widths,
        rows=guide_rows,
        output_path="act9_guide_questions_table.png",
        is_tracing=False,
    )
    img_guide.save("screenshots/act9_guide_questions_table.png", "PNG", quality=95)

if __name__ == "__main__":
    main()
