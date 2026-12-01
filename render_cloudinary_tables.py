from render_table_images import render_table

def main():
    testing_headers = ["Test", "Expected Result", "Pass/Fail"]
    testing_widths = [430, 680, 170]
    testing_rows = [
        ["Open Image Upload.", "Selection controls appear.", "Pass"],
        ["No image is selected.", "Upload button is disabled.", "Pass"],
        ["Select a valid JPG or PNG.", "Local preview appears.", "______"],
        ["Cancel image selection.", "Existing selection remains unchanged.", "______"],
        ["Select an image larger than 5 MB.", "Validation message appears.", "______"],
        ["Upload a valid image.", "Success message and URL appear.", "______"],
        ["Check Cloudinary.", "Uploaded asset is present.", "______"],
        ["Open the returned URL.", "Uploaded image loads.", "______"],
        ["Use the URL in a social post.", "The post displays the uploaded image.", "______"],
    ]

    guide_headers = ["No.", "Guide Question", "Answer"]
    guide_widths = [70, 420, 790]
    guide_rows = [
        [
            "1",
            "What is the purpose of a Cloudinary upload preset?",
            "A Cloudinary upload preset defines predefined upload settings such as the signing mode, allowed file formats (jpg, jpeg, png), and maximum file size limit (5 MB). Using an unsigned preset allows the Flutter client to upload images securely under those restrictions without exposing server credentials."
        ],
        [
            "2",
            "How does a local image preview differ from an uploaded image?",
            "A local image preview uses Image.memory() to render raw image bytes directly from the user's device before any network upload occurs. An uploaded image uses Image.network() to fetch and display the remotely hosted asset from Cloudinary via its returned HTTPS URL."
        ],
        [
            "3",
            "Why is MultipartRequest used for the upload?",
            "http.MultipartRequest sends binary file bytes alongside form fields such as upload_preset in a single HTTP POST payload (multipart/form-data). This is the standard format Cloudinary's /image/upload API expects for receiving image files and metadata together."
        ],
        [
            "4",
            "What is the purpose of secure_url?",
            "secure_url is the permanent HTTPS link returned in Cloudinary's JSON response after a successful upload. The app uses this URL with Image.network() to display the uploaded image and lets the user copy it into a Social Media post."
        ],
        [
            "5",
            "Why must the Cloudinary API Secret stay out of Flutter code?",
            "Flutter web and mobile binaries run on the user's device and can be inspected by anyone, so embedding an API Secret in client code would expose full account control. Using an unsigned upload preset avoids needing the API Secret while enforcing format and size limits server-side."
        ],
    ]

    img_testing = render_table(
        title="Cloudinary Image Upload: Testing Table",
        subtitle="Verification checks for Image Selection, Cloud Upload, and Display",
        headers=testing_headers,
        col_widths=testing_widths,
        rows=testing_rows,
        output_path="cloudinary_testing_table.png",
        is_tracing=False,
    )
    img_testing.save("screenshots/cloudinary_testing_table.png", "PNG", quality=95)

    img_guide = render_table(
        title="Cloudinary Image Upload: Guide Questions & Answers",
        subtitle="Technical explanations for image selection, upload presets, and security",
        headers=guide_headers,
        col_widths=guide_widths,
        rows=guide_rows,
        output_path="cloudinary_guide_questions_table.png",
        is_tracing=False,
    )
    img_guide.save("screenshots/cloudinary_guide_questions_table.png", "PNG", quality=95)

if __name__ == "__main__":
    main()
