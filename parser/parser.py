import re


def parse_text(ocr_results):
    """
    Converts OCR output into clean text and extracts useful fields.
    """

    lines = []

    for item in ocr_results:
        text = item["text"].strip()

        if text:
            lines.append(text)

    full_text = "\n".join(lines)

    return {
        "full_text": full_text,
        "email": extract_email(full_text),
        "phone": extract_phone(full_text),
        "date": extract_date(full_text),
        "amounts": extract_amounts(full_text)
    }


def extract_email(text):
    return re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )


def extract_phone(text):
    return re.findall(
        r"\b\d{10}\b",
        text
    )


def extract_date(text):
    return re.findall(
        r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
        text
    )


def extract_amounts(text):
    return re.findall(
        r"\d+\.\d{2}|\d+",
        text
    )