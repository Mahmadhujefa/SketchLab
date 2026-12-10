# SketchLab -- Photo-to-Sketch Conversion System

SketchLab is a web-based photo-to-sketch application built with
**Python, Flask, OpenCV, and NumPy**. It allows users to upload a
photograph, choose a sketch style, preview the generated result, compare
the original and processed images, and download the sketch.

The project explores classical **computer vision and digital image
processing** techniques through an interactive web application.

> **Implementation note:** Although the academic project title uses the
> phrase "AI-Based," the current implementation uses traditional
> image-processing and computer-vision algorithms with OpenCV. It does
> not train or run a deep-learning model, and it does not require a
> dataset or an external AI API.

## Features

-   Upload an image using the file browser or drag and drop.
-   Supports **JPG, JPEG, and PNG** image formats.
-   Maximum upload size: **10 MB**.
-   Choose from six sketch styles.
-   Preview the uploaded image before conversion.
-   View the original and generated sketch side by side.
-   Use the before-and-after comparison slider.
-   Download the generated sketch.
-   Responsive interface with SketchLab branding.
-   Image processing runs locally through the Flask application; no
    external image API is required.

## Available Sketch Styles

  -----------------------------------------------------------------------
  Style                               Description
  ----------------------------------- -----------------------------------
  **Pencil**                          Soft graphite-style shading and
                                      tonal gradients.

  **Outline**                         Emphasizes structural contours and
                                      outlines.

  **Charcoal**                        Produces darker shadows and
                                      stronger contrast.

  **Fine-Line**                       Creates delicate line details and
                                      textures.

  **Edge**                            Highlights image boundaries using
                                      edge-detection techniques.

  **Stipple**                         Creates a dot-based,
                                      pointillist-style effect.
  -----------------------------------------------------------------------

The appearance of each style can vary depending on the input image.

## Application Screenshots

### 1. SketchLab homepage

![SketchLab homepage](screenshots/01-homepage.png)

### 2. Upload and choose a sketch style

![Upload and style
selection](screenshots/02-upload-and-style-selection.png)

### 3. Image selected and sketch style cards

![Image selected and style
cards](screenshots/03-image-selected-and-style-cards.png)

### 4. Before-and-after comparison

![Before and after comparison
slider](screenshots/04-before-after-comparison.png)

### 5. Original photo and generated sketch

![Original photo and generated
sketch](screenshots/05-original-and-generated-sketch.png)

### 6. Key features and workflow

![Features and workflow](screenshots/06-features-and-workflow.png)

### 7. About SketchLab and technologies

![About and technologies](screenshots/07-about-and-technologies.png)

## Technologies Used

-   **Python** -- application programming language
-   **Flask** -- web framework
-   **OpenCV** -- image processing and computer-vision operations
-   **NumPy** -- numerical and image-array operations
-   **Pillow** -- image verification and handling
-   **HTML5** -- page structure
-   **CSS3** -- styling and responsive layout
-   **JavaScript** -- client-side interactions

## How It Works

1.  **Upload:** The user selects or drops an image into the upload area.
2.  **Validate:** The application checks the file format, size, and
    image validity.
3.  **Select a style:** The user chooses one of the six available sketch
    styles.
4.  **Process:** Flask passes the image and selected style to the
    OpenCV-based sketch engine.
5.  **Preview:** The application displays the original photo and
    generated sketch.
6.  **Compare and download:** The user inspects the result using the
    comparison slider and downloads the sketch.

## Getting Started

Follow these instructions to run SketchLab on a Windows computer.

### Prerequisites

-   Python 3.10 or later
-   pip (Python package installer)
-   Git (optional, for cloning the repository)

### 1. Clone the repository

``` bash
git clone https://github.com/Mahmadhujefa/SketchLab.git
cd SketchLab
```

Alternatively, download the repository as a ZIP file from GitHub and
extract it.

### 2. Create a virtual environment

``` powershell
python -m venv venv
```

### 3. Activate the virtual environment

``` powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation for the current terminal session, run:

``` powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

``` powershell
python -m pip install -r requirements.txt
```

### 5. Run the application

``` powershell
python app\main.py
```

### 6. Open SketchLab in your browser

Visit:

``` text
http://127.0.0.1:5000
```

To stop the Flask development server, press **Ctrl + C** in the
terminal.

## Project Structure

``` text
SketchLab/
│
├── app/
│   ├── main.py                 # Flask application and routes
│   ├── sketch_engine.py        # OpenCV sketch conversion logic
│   ├── test_sketch.py          # Sketch conversion test
│   ├── test_all_styles.py      # Tests the available sketch styles
│   │
│   ├── templates/
│   │   └── index.html          # Main web page
│   │
│   └── static/
│       ├── style.css           # Application styling
│       ├── uploads/            # Uploaded images
│       └── outputs/            # Generated sketch images
│
├── sample_images/              # Sample and test images
├── screenshots/                # Screenshots displayed in this README
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

The `venv/` virtual environment is created locally and should not be
committed to Git.

## Input and Output

-   **Input:** A JPG, JPEG, or PNG photograph up to 10 MB.
-   **Output:** A processed sketch image that can be previewed and
    downloaded.
-   **Supported subjects:** The application is intended for general
    photographs, including people, animals, buildings, landscapes, and
    everyday objects. Results depend on image quality, lighting,
    contrast, and detail.

## Current Scope and Limitations

-   The application uses classical computer-vision and image-processing
    methods; it does not currently use a trained deep-learning model.
-   It does not require a training dataset or external AI service.
-   The current interface accepts JPG, JPEG, and PNG files up to 10 MB.
-   The Flask development server is intended for local development and
    demonstration, not production deployment.

## Future Enhancements

Possible future improvements include:

-   Adding more sketch styles and adjustable processing parameters.
-   Improving the visual quality of individual styles for different
    image categories.
-   Adding options to control contrast, brightness, and sketch
    intensity.
-   Adding batch image conversion.
-   Deploying the application to a production hosting environment.

## Repository

Source code: <https://github.com/Mahmadhujefa/SketchLab>

------------------------------------------------------------------------




## Developed By

**Mahmadhujefa Sadikali Kattimani**

- **LinkedIn:** [Connect with me](https://www.linkedin.com/in/mahmadhujefa-kattimani-484874260/)
- **Email:** [mahammadhujefa@gmail.com](mailto:mahammadhujefa@gmail.com)

---

**SketchLab** – AI-Based Photo-to-Sketch Conversion System Using Computer Vision Techniques.

