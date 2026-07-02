from pdf2image import convert_from_path
import os

# Change this only if your Poppler location changes
POPPLER_PATH = r"C:\poppler\poppler-26.02.0\Library\bin"


def convert_pdf_to_images(pdf_path: str):
    """
    Converts a PDF into PNG images.

    Returns:
        List[str]: Paths of generated images.
    """

    output_folder = os.path.join("uploads", "pdf_pages")
    os.makedirs(output_folder, exist_ok=True)

    # Convert PDF pages into PIL Images
    images = convert_from_path(
        pdf_path,
        poppler_path=POPPLER_PATH
    )

    image_paths = []

    for i, image in enumerate(images, start=1):
        image_path = os.path.join(
            output_folder,
            f"page_{i}.png"
        )

        image.save(image_path, "PNG")
        image_paths.append(image_path)

    return image_paths