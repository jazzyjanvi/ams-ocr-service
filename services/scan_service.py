import os
import shutil

from config import UPLOAD_FOLDER

from core.logging import logger

from processors.pdf import convert_pdf_to_images
from processors.ocr import extract_text

from parser.parser import parse_text
from parser.classifier import classify_document
from parser.confidence import calculate_confidence


async def process_document(file):
    """
    Process uploaded PDF or image document.
    """

    logger.info(f"Received file: {file.filename}")

    # ----------------------------------------------------
    # Create upload folder
    # ----------------------------------------------------
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = UPLOAD_FOLDER / file.filename

    # ----------------------------------------------------
    # Save uploaded file
    # ----------------------------------------------------
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    logger.info(f"File saved to: {file_path}")

    extension = file_path.suffix.lower()

    # ====================================================
    # PDF PROCESSING
    # ====================================================
    if extension == ".pdf":

        logger.info("Starting PDF processing...")

        image_paths = convert_pdf_to_images(str(file_path))

        logger.info(f"Converted PDF into {len(image_paths)} page(s).")

        pages = []

        for index, image_path in enumerate(image_paths):

            logger.info(f"Running OCR on page {index + 1}")

            # OCR
            ocr_text = extract_text(image_path)

            # Parse text
            parsed = parse_text(ocr_text)

            # Document classification
            document_type = classify_document(ocr_text)

            # OCR confidence
            confidence = calculate_confidence(ocr_text)

            pages.append({
                "page": index + 1,
                "document_type": document_type,
                "confidence": confidence,
                "ocr": ocr_text,
                "parsed": parsed
            })

            logger.info(
                f"Page {index + 1} processed successfully "
                f"(Document: {document_type})"
            )

        logger.info("PDF OCR completed successfully.")

        return {
            "filename": file.filename,
            "file_type": "PDF",
            "pages": len(image_paths),
            "images": image_paths,
            "results": pages,
            "message": "PDF OCR completed successfully"
        }

    # ====================================================
    # IMAGE PROCESSING
    # ====================================================
    elif extension in [".jpg", ".jpeg", ".png"]:

        logger.info("Starting image OCR...")

        ocr_text = extract_text(str(file_path))

        parsed = parse_text(ocr_text)

        document_type = classify_document(ocr_text)

        confidence = calculate_confidence(ocr_text)

        logger.info(
            f"Image processed successfully (Document: {document_type})"
        )

        return {
            "filename": file.filename,
            "file_type": "IMAGE",
            "document_type": document_type,
            "confidence": confidence,
            "ocr": ocr_text,
            "parsed": parsed,
            "message": "Image OCR completed successfully"
        }

    # ====================================================
    # UNSUPPORTED FILE
    # ====================================================
    else:

        logger.warning(f"Unsupported file type: {extension}")

        return {
            "filename": file.filename,
            "file_type": "UNKNOWN",
            "message": "Unsupported file type. Please upload PDF, JPG, JPEG or PNG."
        }