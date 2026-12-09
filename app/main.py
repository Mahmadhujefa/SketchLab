import os
import uuid
from flask import Flask, render_template, request
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename

from sketch_engine import convert_sketch

# Base paths relative to this file (E:\bnmit\photo_to_sketch_cv\app)
APP_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(APP_DIR, "static", "uploads")
OUTPUT_FOLDER = os.path.join(APP_DIR, "static", "outputs")

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB limit

SUPPORTED_STYLES = {
    "pencil",
    "outline",
    "charcoal",
    "fine_line",
    "edge",
    "stipple",
}
DEFAULT_STYLE = "pencil"

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE_BYTES

# Ensure upload and output directories exist when the app starts
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def _has_allowed_extension(filename: str) -> bool:
    """Return True if the filename ends with an allowed image extension."""
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTENSIONS


def _is_valid_image_file(filepath: str) -> bool:
    """Verify that the saved file is a genuine, readable image using Pillow."""
    try:
        with Image.open(filepath) as img:
            img.verify()
        return True
    except (UnidentifiedImageError, OSError, Exception):
        return False


def _resolve_and_validate_style(raw_style: str | None) -> tuple[str, str | None]:
    """
    Normalize and validate the requested sketch style.
    Returns (normalized_style, error_message).
    """
    if raw_style is None or raw_style.strip() == "":
        return DEFAULT_STYLE, None

    normalized = raw_style.strip().lower().replace("-", "_")
    if normalized not in SUPPORTED_STYLES:
        return DEFAULT_STYLE, (
            f"Unsupported sketch style '{raw_style}'. "
            "Please choose a valid style such as pencil, outline, charcoal, fine_line, edge, or stipple."
        )

    return normalized, None


@app.route("/", methods=["GET", "POST"])
def index():
    """Render the home page and handle photo-to-sketch uploads."""
    error_message = None
    original_filename = None
    sketch_filename = None
    selected_style = DEFAULT_STYLE

    if request.method == "POST":
        raw_style = request.form.get("style")
        selected_style, style_error = _resolve_and_validate_style(raw_style)

        if style_error is not None:
            return render_template(
                "index.html",
                error=style_error,
                original_filename=None,
                sketch_filename=None,
                selected_style=selected_style,
            )

        # Check whether the form included a file field
        if "photo" not in request.files:
            error_message = "No file field found in the request. Please select an image."
            return render_template(
                "index.html",
                error=error_message,
                original_filename=original_filename,
                sketch_filename=sketch_filename,
                selected_style=selected_style,
            )

        uploaded_file = request.files["photo"]

        # Check whether the user actually picked a file
        if not uploaded_file or uploaded_file.filename == "":
            error_message = "Please choose a JPG, JPEG, or PNG image before converting."
            return render_template(
                "index.html",
                error=error_message,
                original_filename=original_filename,
                sketch_filename=sketch_filename,
                selected_style=selected_style,
            )

        safe_name = secure_filename(uploaded_file.filename)
        if not safe_name or not _has_allowed_extension(safe_name):
            error_message = "Unsupported file format. Please upload a JPG, JPEG, or PNG image."
            return render_template(
                "index.html",
                error=error_message,
                original_filename=original_filename,
                sketch_filename=sketch_filename,
                selected_style=selected_style,
            )

        _, ext = os.path.splitext(safe_name.lower())
        unique_id = uuid.uuid4().hex[:12]

        # Unique names prevent collisions when multiple photos are uploaded
        saved_upload_name = f"upload_{unique_id}{ext}"
        saved_sketch_name = f"sketch_{selected_style}_{unique_id}.jpg"

        upload_path = os.path.join(app.config["UPLOAD_FOLDER"], saved_upload_name)
        output_path = os.path.join(app.config["OUTPUT_FOLDER"], saved_sketch_name)

        try:
            uploaded_file.save(upload_path)

            # Confirm the uploaded bytes form a valid image
            if not _is_valid_image_file(upload_path):
                if os.path.exists(upload_path):
                    os.remove(upload_path)
                error_message = "The uploaded file is not a valid or readable image."
                return render_template(
                    "index.html",
                    error=error_message,
                    original_filename=None,
                    sketch_filename=None,
                    selected_style=selected_style,
                )

            # Run the selected OpenCV sketch style via the router
            convert_sketch(
                input_path=upload_path,
                style=selected_style,
                output_path=output_path,
            )

            original_filename = saved_upload_name
            sketch_filename = saved_sketch_name

        except Exception as exc:
            # Clean up partial files if conversion fails
            if os.path.exists(upload_path):
                os.remove(upload_path)
            if os.path.exists(output_path):
                os.remove(output_path)
            error_message = f"Could not convert image into a sketch: {exc}"

    return render_template(
        "index.html",
        error=error_message,
        original_filename=original_filename,
        sketch_filename=sketch_filename,
        selected_style=selected_style,
    )


if __name__ == "__main__":
    # Run locally on 127.0.0.1:5000 for development and testing
    app.run(host="127.0.0.1", port=5000, debug=True)