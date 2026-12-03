from app.ai_service import contains_unsupported_numbers

from app.ai_service import is_meaningful_improvement
from app.ai_service import contains_unsupported_terms


def test_rejects_unchanged_bullet():
    assert not is_meaningful_improvement(
        "AI Software Engineer with an M.Sc.",
        "AI Software Engineer with an M.Sc.",
    )


def test_accepts_changed_bullet():
    original = (
        "Created REST APIs using FastAPI."
    )

    improved = (
        "Used FastAPI to build REST endpoints "
        "for the application."
    )

    assert is_meaningful_improvement(
        original,
        improved,
    )

def test_rejects_invented_percentage():
    original = "Built a ticket classification application."
    improved = "Built a ticket classification application with 45% accuracy improvement."

    assert contains_unsupported_numbers(original, improved) is True


def test_allows_existing_number():
    original = "Built 3 machine learning projects."
    improved = "Developed 3 machine learning projects."

    assert contains_unsupported_numbers(original, improved) is False


def test_allows_text_without_numbers():
    original = "Built a ticket classification application."
    improved = "Developed a ticket classification application."

    assert contains_unsupported_numbers(original, improved) is False


def test_rejects_unsupported_imbalanced_claim():
    original = "Achieved 99.2% weighted F1 on 1,320 samples."
    improved = "Achieved 99.2% weighted F1 on 1,320 imbalanced samples."

    assert contains_unsupported_terms(original, improved)


def test_allows_term_already_in_original():
    original = "Deployed an automated classification system."
    improved = "Built and deployed an automated classification system."

    assert not contains_unsupported_terms(original, improved)


def test_allows_rewrite_without_unsupported_terms():
    original = "Created a text classifier using Python."
    improved = "Developed a text classification tool using Python."

    assert not contains_unsupported_terms(original, improved)

def test_rejects_unsupported_containerization_claim():
    original = "Added Docker and GitHub Actions CI."
    improved = (
        "Added Docker containerization and GitHub Actions CI."
    )

    assert contains_unsupported_terms(original, improved)


def test_rejects_unsupported_remediation_claim():
    original = "Built a FastAPI copilot that manages incidents."
    improved = (
        "Built a FastAPI copilot that orchestrates "
        "automated remediation."
    )

    assert contains_unsupported_terms(original, improved)

def test_rejects_superficial_synonym_rewrite():
    original = (
        "Compared four classifiers using five-fold "
        "cross-validation."
    )

    improved = (
        "Evaluated four classifiers using five-fold "
        "cross-validation."
    )

    assert not is_meaningful_improvement(original, improved)


from app.ai_service import is_generic_statement


def test_rejects_eager_to_learn_statement():
    assert is_generic_statement(
        "Recent graduate eager to learn emerging technologies."
    )


def test_rejects_passionate_about_statement():
    assert is_generic_statement(
        "Passionate about collaborative problem solving."
    )


def test_accepts_technical_project_statement():
    assert not is_generic_statement(
        "Built a hand gesture recognition system using MediaPipe and OpenCV."
    )


def test_accepts_quantified_achievement():
    assert not is_generic_statement(
        "Authored automated tests with 13/13 tests passing."
    )
