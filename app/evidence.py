
import re



def is_likely_truncated(sentence: str) -> bool:
    """
    Identify common signs that a resume sentence
    was cut off before its meaning was complete.
    """

    text = sentence.strip().rstrip(" \t,;:")

    unfinished_endings = (
        r"\b(?:and|or|but|with|for|to|of|in|by|"
        r"using|including|such as|versus|vs\.?)$"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|"
        r"ten|\d+)[- ]year$"
        r"|\bon\s+\d[\d,]*(?:\.\d+)?\s+imbalanced$"
        r"|\bcontrolled$"
        r"|\bfeature engineering$"
    )

    # Detect short, incomplete phrases beginning with a
    # relational verb that requires missing context.
    unfinished_starts = (
        r"^(?:mapped|converted|translated|linked|connected|"
        r"matched|aligned|associated)\s+to\b"
    )

    if re.search(unfinished_endings, text, re.IGNORECASE):
        return True

    if re.search(unfinished_starts, text, re.IGNORECASE):
        return True

    return False


def extract_resume_evidence(resume_text: str) -> list[dict]:
    """
    Split resume text into evidence segments and assign IDs.
    Skip very short and likely truncated segments.
    """

    sentences = re.split(
        r"(?<=[.!?])\s+|\n+",
        resume_text.strip(),
    )

    evidence = []

    for index, sentence in enumerate(sentences, start=1):
        sentence = sentence.strip()

        if len(sentence) < 10:
            continue

        if is_likely_truncated(sentence):
            continue

        evidence.append({
            "evidence_id": f"R{index}",
            "original_text": sentence,
        })

    return evidence


def validate_evidence(
    evidence_id: str,
    evidence_list: list[dict],
) -> bool:
    """Check whether an evidence ID exists in the extracted resume."""

    valid_ids = {
        item["evidence_id"]
        for item in evidence_list
    }

    return evidence_id in valid_ids