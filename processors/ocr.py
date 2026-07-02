import easyocr

from config import OCR_LANGUAGE, USE_GPU, CONFIDENCE_THRESHOLD

reader = None


def get_reader():
    global reader

    if reader is None:
        reader = easyocr.Reader(
            OCR_LANGUAGE,
            gpu=USE_GPU
        )

    return reader


def extract_text(image_path: str):

    reader = get_reader()

    results = reader.readtext(image_path)

    extracted_text = []

    for result in results:

        text = result[1].strip()
        confidence = float(result[2])

        if not text:
            continue

        if confidence < CONFIDENCE_THRESHOLD:
            continue

        extracted_text.append({
            "text": text,
            "confidence": round(confidence, 3)
        })

    return extracted_text