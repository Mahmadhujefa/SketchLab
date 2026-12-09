import os
import sys

# Ensure the 'app' directory is on Python's module search path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from sketch_engine import convert_to_pencil_sketch


def main() -> None:
    input_path = os.path.normpath(os.path.join(CURRENT_DIR, "..", "sample_images", "test.jpg"))
    output_path = os.path.normpath(os.path.join(CURRENT_DIR, "..", "sample_images", "sketch_output.jpg"))

    print(f"Input image:  {input_path}")
    print(f"Output sketch: {output_path}")

    try:
        sketch = convert_to_pencil_sketch(
            input_path=input_path,
            output_path=output_path,
        )
        print(f"SUCCESS: Sketch generated with shape {sketch.shape} and saved.")
    except FileNotFoundError as exc:
        print(f"FAILURE (File Not Found): {exc}")
        print("Tip: Place a test image named 'test.jpg' inside the 'sample_images' folder.")
    except ValueError as exc:
        print(f"FAILURE (Invalid Image): {exc}")
    except Exception as exc:
        print(f"FAILURE (Unexpected Error): {exc}")


if __name__ == "__main__":
    main()