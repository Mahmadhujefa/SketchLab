import os
import sys

# Add the 'app' directory to sys.path so 'sketch_engine' can be imported
# regardless of the current working directory.
APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

from sketch_engine import convert_sketch

STYLES_TO_TEST = [
    ("pencil", "pencil_test.jpg"),
    ("outline", "outline_test.jpg"),
    ("charcoal", "charcoal_test.jpg"),
    ("fine_line", "fine_line_test.jpg"),
    ("edge", "edge_test.jpg"),
    ("stipple", "stipple_test.jpg"),
]


def main() -> None:
    project_root = os.path.normpath(os.path.join(APP_DIR, ".."))
    sample_dir = os.path.join(project_root, "sample_images")
    input_path = os.path.join(sample_dir, "test.jpg")

    print(f"Input image: {input_path}")
    print("-" * 50)

    if not os.path.isfile(input_path):
        print(f"ERROR: Sample input image not found at '{input_path}'.")
        print("Place a valid image named 'test.jpg' inside 'sample_images' and try again.")
        return

    for style_name, output_filename in STYLES_TO_TEST:
        output_path = os.path.join(sample_dir, output_filename)
        try:
            result = convert_sketch(
                input_path=input_path,
                style=style_name,
                output_path=output_path,
            )
            print(
                f"[SUCCESS] Style '{style_name}' -> saved to '{output_path}' "
                f"| shape: {result.shape}"
            )
        except Exception as exc:
            print(f"[FAILED]  Style '{style_name}' -> {exc}")


if __name__ == "__main__":
    main()