"""Entry: One Image - A Friendly Robot Trying to Bake Bread.

Copies the bundled 1024x1024 image to /output/entry.png.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    # Prefer the compressed JPEG (227 KB, well under the 1 MiB gate);
    # fall back to a PNG if only that is bundled.
    for name in ("entry.jpg", "entry.png"):
        src = os.path.join(here, name)
        if os.path.isfile(src) and os.path.getsize(src) > 0:
            break
    else:
        raise FileNotFoundError("bundled entry image not found")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    assert 0 < size <= 1_048_576, f"entry.png is {size} bytes, over 1 MiB gate"


if __name__ == "__main__":
    main()
