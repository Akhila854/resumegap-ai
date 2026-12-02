
import json
import os
import re

from dotenv import load_dotenv
from groq import Groq

from app.evidence import (
    extract_resume_evidence,
    validate_evidence,
)


load_dotenv()


def contains_unsupported_numbers(
    original_text: str,
    improved_text: str,
) -> bool:
    """Reject numbers that were not present in the original sentence."""

    original_numbers = set(
        re.findall(r"\b\d+(?:\.\d+)?%?\b", original_text)
    )

    improved_numbers = set(
        re.findall(r"\b\d+(?:\.\d+)?%?\b", improved_text)
    )

    return not improved_numbers.issubset(original_numbers)


def contains_unsupported_terms(
    original_text: str,
    improved_text: str,
) -> bool:
    """Flag selected important terms added by the AI."""

    important_terms = [
        "imbalanced",
        "balanced",
        "production",
        "deployed",
        "optimized",
        "real-time",
        "real time",
        "scalable",
        "automated",
        "enterprise",
        "end-to-end",
    ]

    original = original_text.lower()
    improved = improved_text.lower()

    for term in important_terms:
        if term in improved and term not in original:
            return True

    return False


def is_meaningful_improvement(
    original_text: str,
    improved_text: str,
) -> bool:
    """Reject suggestions that are identical after normalization."""

    normalize = lambda text: re.sub(
        r"\W+", "", text.lower()
    )

    return normalize(original_text) != normalize(improved_text)


def improve_resume_bullets(resume_text: str) -> list[dict]:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing.")

    evidence = extract_resume_evidence(resume_text)

    if not evidence:
        return []

    client = Groq(api_key=api_key)

    prompt = f"""
You are a careful resume writing assistant.

Improve existing resume sentences using only facts explicitly
stated in the supplied evidence.

STRICT RULES:
1. Never invent metrics, numbers, tools, achievements or outcomes.
2. Never invent job responsibilities.
3. Do not imply professional experience if only project experience exists.
4. Preserve the original meaning.
5. Improve grammar, clarity and professional wording only.
6. Every suggestion must reference its original evidence_id.
7. Skip sentences that cannot be safely improved.
8. Return no more than 5 improved bullets.

Original resume evidence:
{json.dumps(evidence, indent=2)}

Return this JSON structure:
{{
    "improved_bullets": [
        {{
            "evidence_id": "R1",
            "improved_text": "Improved bullet point"
        }}
    ]
}}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
        max_completion_tokens=2048,
    )

    if not response.choices:
        raise ValueError("Groq returned no response choices.")

    choice = response.choices[0]
    content = choice.message.content

    if not content or not content.strip():
        raise ValueError(
            f"Groq returned an empty response. "
            f"Finish reason: {choice.finish_reason}"
        )

    try:
        result = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Groq returned invalid JSON. "
            f"Finish reason: {choice.finish_reason}"
        ) from exc

    if not isinstance(result, dict):
        raise ValueError("Groq response must be a JSON object.")

    bullets = result.get("improved_bullets", [])

    if not isinstance(bullets, list):
        raise ValueError("Improved bullets must be a JSON list.")

    validated_bullets = []

    evidence_by_id = {
        item["evidence_id"]: item["original_text"]
        for item in evidence
    }

    
    for bullet in bullets[:5]:
        if not isinstance(bullet, dict):
            continue

        evidence_id = bullet.get("evidence_id")
        improved_text = bullet.get("improved_text", "")

        if not isinstance(evidence_id, str):
            continue

        if not isinstance(improved_text, str):
            continue

        improved_text = improved_text.strip()

        if not improved_text:
            continue

        if not validate_evidence(evidence_id, evidence):
            continue

        # Retrieve the original sentence before validation.
        original_text = evidence_by_id[evidence_id]

        if contains_unsupported_numbers(
            original_text,
            improved_text,
        ):
            continue

        if not is_meaningful_improvement(
            original_text,
            improved_text,
        ):
            continue

        validated_bullets.append({
            "original_text": original_text,
            "improved_text": improved_text,
            "evidence": evidence_id,
        })

    return validated_bullets
