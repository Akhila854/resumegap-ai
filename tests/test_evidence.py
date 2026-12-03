from app.evidence import (
    extract_resume_evidence,
    validate_evidence,
)


def test_extract_resume_evidence():
    resume = (
        "Built a ticket classifier using Python. "
        "Created REST APIs using FastAPI."
    )

    result = extract_resume_evidence(resume)

    assert len(result) == 2
    assert result[0]["evidence_id"] == "R1"
    assert result[1]["evidence_id"] == "R2"


def test_valid_evidence_id():
    evidence = [
        {
            "evidence_id": "R1",
            "original_text": "Built an application using Python.",
        }
    ]

    assert validate_evidence("R1", evidence) is True


def test_invalid_evidence_id():
    evidence = [
        {
            "evidence_id": "R1",
            "original_text": "Built an application using Python.",
        }
    ]

    assert validate_evidence("R5", evidence) is False


from app.evidence import is_likely_truncated


def test_detects_truncated_two_year_phrase():
    assert is_likely_truncated(
        "Churn was 42.71% for two-year"
    )


def test_detects_sentence_ending_with_for():
    assert is_likely_truncated(
        "Worked on machine learning for"
    )


def test_accepts_complete_resume_bullet():
    assert not is_likely_truncated(
        "Built a ticket classification application using Python"
    )

def test_detects_incomplete_imbalanced_dataset_phrase():
    sentence = (
        "Developed a text classifier, achieving "
        "99.2% weighted F1 on 1,320 imbalanced"
    )

    assert is_likely_truncated(sentence)

def test_detects_incomplete_controlled_phrase():
    assert is_likely_truncated(
        "Built a FastAPI copilot that manages controlled"
    )


def test_detects_incomplete_feature_engineering_phrase():
    assert is_likely_truncated(
        "Built a churn prediction pipeline, including preprocessing, feature engineering"
    )


def test_detects_incomplete_mapped_to_fragment():
    assert is_likely_truncated("mapped to actions.")


def test_detects_incomplete_converted_to_fragment():
    assert is_likely_truncated("converted to another format.")


def test_accepts_complete_mapped_bullet():
    assert not is_likely_truncated(
        "Mapped recognized gestures to application actions."
    )


def test_accepts_complete_fastapi_bullet():
    assert not is_likely_truncated(
        "Implemented FastAPI background tasks and added eight tests."
    )