# services/image_service.py

from pathlib import Path
from PIL import Image


MAX_IMAGE_SIZE = (2000, 2000)
JPEG_QUALITY = 85


def process_image(
    image_path: Path
) -> Path:
    """
    Optimize image before sending
    to Gemini.
    """

    image = Image.open(image_path)

    # Convert RGBA/P mode to RGB
    if image.mode != "RGB":
        image = image.convert(
            "RGB"
        )

    # Resize if image is too large
    image.thumbnail(
        MAX_IMAGE_SIZE
    )

    # Save optimized version
    image.save(
        image_path,
        format="JPEG",
        quality=JPEG_QUALITY,
        optimize=True
    )

    return image_path


def get_image_info(
    image_path: Path
):
    image = Image.open(
        image_path
    )

    return {
        "width": image.width,
        "height": image.height,
        "mode": image.mode,
        "format": image.format
    }