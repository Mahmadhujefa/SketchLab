import os
import cv2
import numpy as np


def _dodge_blend(front: np.ndarray, back: np.ndarray) -> np.ndarray:
    """
    Apply color dodge blending between a grayscale front image and a
    blurred inverted back image to create a pencil sketch effect.
    """
    front_f = front.astype(np.float32)
    back_f = back.astype(np.float32)

    # Avoid division by zero where the inverted blur reaches 255
    denominator = np.clip(255.0 - back_f, 1.0, 255.0)
    sketch = (front_f * 255.0) / denominator

    # Clamp values to valid 8-bit image range [0, 255]
    return np.clip(sketch, 0, 255).astype(np.uint8)


def _ensure_odd_kernel(size: int, minimum: int = 1) -> int:
    """Ensure a filter kernel size is a positive odd integer."""
    k = max(minimum, int(size))
    if k % 2 == 0:
        k += 1
    return k


def _load_and_validate_image(input_path: str) -> np.ndarray:
    """Validate path and load a color image (BGR) using OpenCV."""
    if not input_path or not isinstance(input_path, str):
        raise ValueError("Invalid input image path provided.")

    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Image file not found: {input_path}")

    image = cv2.imread(input_path, cv2.IMREAD_COLOR)
    if image is None or image.size == 0:
        raise ValueError(f"Unable to read a valid image from: {input_path}")

    return image


def _save_if_requested(image: np.ndarray, output_path: str | None) -> None:
    """Save a processed image to disk when output_path is supplied."""
    if output_path:
        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        saved = cv2.imwrite(output_path, image)
        if not saved:
            raise IOError(f"Failed to save sketch image to: {output_path}")


def convert_to_pencil_sketch(
    input_path: str,
    output_path: str | None = None,
    blur_kernel_size: int = 21,
) -> np.ndarray:
    """
    Convert a general photograph (people, animals, buildings, landscapes,
    or objects) into a pencil sketch using OpenCV and NumPy.

    Steps:
    1. Validate the input image path and load the image.
    2. Convert the image to grayscale.
    3. Invert the grayscale image.
    4. Smooth the inverted image with a Gaussian blur.
    5. Blend grayscale and blurred-inverted images using color dodge.
    6. Optionally save the sketch to output_path.
    """
    image = _load_and_validate_image(input_path)
    kernel_size = _ensure_odd_kernel(blur_kernel_size, minimum=1)

    # Step 1: Convert color photo to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 2: Invert the grayscale image
    inverted_gray = 255 - gray_image

    # Step 3: Apply Gaussian blur to the inverted image
    blurred_inverted = cv2.GaussianBlur(
        inverted_gray, (kernel_size, kernel_size), sigmaX=0
    )

    # Step 4: Color dodge blend to produce pencil sketch shading & outlines
    sketch_image = _dodge_blend(gray_image, blurred_inverted)

    _save_if_requested(sketch_image, output_path)
    return sketch_image


def convert_to_outline_sketch(
    input_path: str,
    output_path: str | None = None,
    block_size: int = 11,
    c_value: int = 4,
) -> np.ndarray:
    """
    Convert a photograph into a clean outline sketch using bilateral
    smoothing and adaptive thresholding.
    """
    image = _load_and_validate_image(input_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Smooth micro-texture while preserving distinct structural boundaries
    smoothed = cv2.bilateralFilter(gray, d=7, sigmaColor=55, sigmaSpace=55)

    odd_block = _ensure_odd_kernel(block_size, minimum=3)
    outline_image = cv2.adaptiveThreshold(
        smoothed,
        maxValue=255,
        adaptiveMethod=cv2.ADAPTIVE_THRESH_MEAN_C,
        thresholdType=cv2.THRESH_BINARY,
        blockSize=odd_block,
        C=c_value,
    )

    _save_if_requested(outline_image, output_path)
    return outline_image


def convert_to_charcoal_sketch(
    input_path: str,
    output_path: str | None = None,
    blur_kernel_size: int = 25,
) -> np.ndarray:
    """
    Convert a photograph into a dark, high-contrast charcoal sketch using
    dodge shading, smoothing, and tonal contrast normalization.
    """
    image = _load_and_validate_image(input_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    kernel_size = _ensure_odd_kernel(blur_kernel_size, minimum=3)
    inverted = 255 - gray
    blurred_inv = cv2.GaussianBlur(inverted, (kernel_size, kernel_size), sigmaX=0)

    # Base sketch shading blended with slightly darkened grayscale tones
    base_sketch = _dodge_blend(gray, blurred_inv).astype(np.float32)
    darkened_gray = np.clip(gray.astype(np.float32) * 0.72, 0, 255)
    charcoal_mix = 0.55 * base_sketch + 0.45 * darkened_gray

    # Soften grain like charcoal powder and stretch contrast for deeper blacks
    charcoal_soft = cv2.GaussianBlur(
        np.clip(charcoal_mix, 0, 255).astype(np.uint8), (3, 3), sigmaX=0
    )
    charcoal_image = cv2.normalize(
        charcoal_soft, None, alpha=15, beta=250, norm_type=cv2.NORM_MINMAX
    )

    _save_if_requested(charcoal_image, output_path)
    return charcoal_image


def convert_to_fine_line_sketch(
    input_path: str,
    output_path: str | None = None,
    blur_kernel_size: int = 9,
) -> np.ndarray:
    """
    Convert a photograph into a crisp fine-line sketch preserving delicate
    details and subtle edges.
    """
    image = _load_and_validate_image(input_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Narrow blur radius keeps fine lines delicate rather than broad smudges
    narrow_kernel = _ensure_odd_kernel(blur_kernel_size, minimum=3)
    inverted = 255 - gray
    blurred_inv = cv2.GaussianBlur(
        inverted, (narrow_kernel, narrow_kernel), sigmaX=0
    )
    dodge = _dodge_blend(gray, blurred_inv).astype(np.float32)

    # Compute fine gradient magnitude to accentuate thin lines gently
    grad_x = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    grad_y = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    grad_mag = cv2.magnitude(grad_x, grad_y)
    grad_norm = cv2.normalize(grad_mag, None, 0, 90, cv2.NORM_MINMAX)

    fine_lines = np.clip(dodge - 0.35 * grad_norm, 0, 255).astype(np.uint8)

    _save_if_requested(fine_lines, output_path)
    return fine_lines


def convert_to_edge_sketch(
    input_path: str,
    output_path: str | None = None,
    low_threshold: int = 60,
    high_threshold: int = 150,
) -> np.ndarray:
    """
    Convert a photograph into a clean line-art edge sketch using Canny edge
    detection inverted onto a white background.
    """
    image = _load_and_validate_image(input_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Light blur reduces noise speckles before edge extraction
    denoised = cv2.GaussianBlur(gray, (5, 5), sigmaX=0)
    edges = cv2.Canny(denoised, threshold1=low_threshold, threshold2=high_threshold)

    # Invert so edges appear as dark lines on a white sheet
    edge_sketch = 255 - edges

    _save_if_requested(edge_sketch, output_path)
    return edge_sketch


def convert_to_stipple_sketch(
    input_path: str,
    output_path: str | None = None,
    dot_scale: int = 2,
) -> np.ndarray:
    """
    Convert a photograph into a stipple (dot-shaded) sketch using a
    deterministic NumPy dot pattern weighted by image darkness.
    """
    image = _load_and_validate_image(input_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY).astype(np.float32)

    height, width = gray.shape
    scale = max(1, int(dot_scale))

    # Deterministic pseudo-random pattern seeded from image dimensions
    rng = np.random.default_rng(seed=(height * 1009 + width * 9173) % (2**32))

    # Build a coarse dot grid and scale back up for visible stipple dots
    grid_h = max(1, height // scale)
    grid_w = max(1, width // scale)
    noise_grid = rng.random((grid_h, grid_w), dtype=np.float32)
    dot_field = cv2.resize(noise_grid, (width, height), interpolation=cv2.INTER_NEAREST)

    # Darkness is 0.0 on pure white and 1.0 on pure black
    darkness = (255.0 - gray) / 255.0

    # Place dark stipple marks where local darkness exceeds the threshold
    stipple_mask = dot_field < (darkness * 0.85)
    stipple_image = np.where(stipple_mask, 35, 252).astype(np.uint8)

    _save_if_requested(stipple_image, output_path)
    return stipple_image


STYLE_HANDLERS = {
    "pencil": convert_to_pencil_sketch,
    "outline": convert_to_outline_sketch,
    "charcoal": convert_to_charcoal_sketch,
    "fine_line": convert_to_fine_line_sketch,
    "edge": convert_to_edge_sketch,
    "stipple": convert_to_stipple_sketch,
}


def convert_sketch(
    input_path: str,
    style: str = "pencil",
    output_path: str | None = None,
) -> np.ndarray:
    """Dispatch conversion to the selected sketch style."""
    normalized_style = (style or "pencil").strip().lower().replace("-", "_")
    handler = STYLE_HANDLERS.get(normalized_style)
    if handler is None:
        supported = ", ".join(STYLE_HANDLERS.keys())
        raise ValueError(f"Unsupported sketch style '{style}'. Choose from: {supported}")

    return handler(input_path=input_path, output_path=output_path)