from PIL import Image, UnidentifiedImageError
import uuid
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge
from database import init_db, save_problem, get_all_problems
app = Flask(__name__)
import os

app.config["UPLOAD_FOLDER"] = os.path.join(
    app.root_path,"uploads"
)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

ALLOWED_IMAGE_FORMATS = {"PNG", "JPEG", "WEBP"}
Image.MAX_IMAGE_PIXELS = 20_000_000
def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

def save_uploaded_image(image):
    if not image or not image.filename:
        return None

    if not allowed_file(image.filename):
        return None

    try:
        image.stream.seek(0)

        with Image.open(image.stream) as img:
            if img.format not in ALLOWED_IMAGE_FORMATS:
                return None

            img.verify()

        image.stream.seek(0)

        safe_name = secure_filename(image.filename)
        extension = safe_name.rsplit(".", 1)[1].lower()

        unique_filename = f"{uuid.uuid4().hex}.{extension}"

        image_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            unique_filename
        )

        image.save(image_path)

        return unique_filename

    except (
        UnidentifiedImageError,
        Image.DecompressionBombError,
        OSError
    ):
        return None
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
init_db()


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/problems")
def explore_problems():
    problems = get_all_problems()
    return render_template("problems.html", problems=problems)

@app.route("/report", methods=["GET", "POST"])
def report_problem():
    if request.method == "POST":
        uploaded_image = request.files.get("problemImage")

        image_filename = save_uploaded_image(uploaded_image)

        if not image_filename:
            return "Please upload a valid PNG, JPG, JPEG, or WEBP photograph."

        save_problem(request.form, image_filename)

        return "Your problem report was saved successfully!"

    return render_template("report.html")

@app.errorhandler(RequestEntityTooLarge)
def handle_large_file(error):
    return "Your photograph is too large. Please upload an image smaller than 5 MB.", 413


if __name__ == "__main__":
    app.run(debug=True, port=5001)
