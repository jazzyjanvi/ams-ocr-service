def calculate_confidence(ocr_results):
    """
    Calculate OCR confidence statistics.
    """

    if not ocr_results:
        return {
            "average": 0.0,
            "minimum": 0.0,
            "maximum": 0.0,
            "total_words": 0
        }

    scores = [item["confidence"] for item in ocr_results]

    return {
        "average": round(sum(scores) / len(scores), 3),
        "minimum": round(min(scores), 3),
        "maximum": round(max(scores), 3),
        "total_words": len(scores)
    }