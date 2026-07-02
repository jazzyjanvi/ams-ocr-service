def classify_document(ocr_text):

    full_text = " ".join(
        [item["text"].lower() for item in ocr_text]
    )

    if "invoice" in full_text:
        return "Invoice"

    if "receipt" in full_text:
        return "Receipt"

    if "aadhaar" in full_text:
        return "Aadhaar Card"

    if "income tax" in full_text or "permanent account number" in full_text:
        return "PAN Card"

    if "passport" in full_text:
        return "Passport"

    if "driving licence" in full_text:
        return "Driving Licence"

    if "bank statement" in full_text:
        return "Bank Statement"

    return "Unknown"