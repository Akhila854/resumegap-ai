
import json
import os
import re
from difflib import SequenceMatcher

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
        "deployment",
        "optimized",
        "optimization",
        "real-time",
        "real time",
        "scalable",
        "automated",
        "automation",
        "enterprise",
        "end-to-end",
        "containerization",
        "containerized",
        "remediation",
        "orchestration",
        "orchestrates",
        "similarity search",
        "vector search",
        "pipeline",
        "leadership",
    ]

    original = original_text.lower()
    improved = improved_text.lower()

    for term in important_terms:
        if term in improved and term not in original:
            return True

    return False


def is_generic_statement(text: str) -> bool:
    """Reject generic personal statements without professional substance."""

    generic_phrases = [
        "eager to learn",
        "interested in learning",
        "passionate about",
        "enjoy solving problems",
        "enjoy working in teams",
        "enjoy working with teams",
        "collaborative problem solving",
        "team player",
        "hardworking",
        "self-motivated",
        "quick learner",
        "strong communication skills",
    ]

    normalized_text = text.lower()

    return any(
        phrase in normalized_text
        for phrase in generic_phrases
    )


def is_meaningful_improvement(
    original_text: str,
    improved_text: str,
) -> bool:
    """Reject unchanged and overly similar rewrites."""

    def normalize(text: str) -> list[str]:
        return re.findall(r"\b\w+\b", text.lower())

    original = normalize(original_text)
    improved = normalize(improved_text)

    if not original or not improved:
        return False

    similarity = SequenceMatcher(
        None,
        original,
        improved,
    ).ratio()

    # Reject rewrites that are too similar.
    return similarity < 0.75


def improve_resume_bullets(resume_text: str) -> list[dict]:
    """Generate evidence-based resume bullet improvements."""

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing.")

    evidence = extract_resume_evidence(resume_text)

    if not evidence:
        return []

    client = Groq(api_key=api_key)

    prompt = f"""
You are an expert resume editor helping early-career AI and
software engineering candidates.

Your task is to improve existing experience and project
bullet points using only the supplied resume evidence.

QUALITY REQUIREMENTS:

1. Every suggestion must provide a meaningful improvement,
   not merely replace one verb with a synonym.
2. Improve sentence structure, clarity, specificity, or readability.
3. Preserve all original metrics, technical details, and factual meaning.
4. Do not rewrite an already clear and professional bullet just to make a change.
5. If a bullet is already strong, skip it.
6. Prefer returning 1-3 high-quality suggestions over 5 superficial suggestions.
7. Do not change words merely to create a different-sounding sentence.
8. A suggestion must make the original bullet noticeably clearer,
   more concise, or better structured. If it does not, skip it.
9. Do not replace technical terms with synonyms unless the replacement
   improves precision.

STRICT FACTUAL RULES:

1. Never invent metrics, numbers, percentages, or dates.
2. Never invent tools, frameworks, technologies, or skills.
3. Never invent responsibilities, projects, or outcomes.
4. Never claim deployment, optimization, automation,
   production experience, or leadership unless explicitly
   supported by the evidence.
5. Never imply professional experience when the evidence
   describes only academic or personal projects.
6. Do not exaggerate the candidate's level of ownership.
7. Every improved bullet must reference a valid evidence_id.
8. Use only the supplied evidence. Do not combine facts
   from separate evidence items.

WHAT TO SKIP:

- Career objectives and job-seeking statements.
- Short professional identity statements.
- Education or qualification fragments that do not describe
  an accomplishment or meaningful activity.
- Incomplete statements.
- Sentences that cannot be meaningfully improved without
  adding new information.

IMPORTANT:

A shorter output is better than an invented achievement.
If a sentence has no meaningful improvement, skip it.
Do not rewrite a sentence just to replace a word with a synonym.

Return no more than 5 improved bullets.

Resume evidence:
{json.dumps(evidence, indent=2)}

Return valid JSON in this exact structure:

{{
    "improved_bullets": [
        {{
            "evidence_id": "R1",
            "improved_text": "Meaningfully improved resume bullet"
        }}
    ]
}}

If no evidence can be meaningfully improved, return:

{{
    "improved_bullets": []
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

        original_text = evidence_by_id[evidence_id]

        if is_generic_statement(original_text):
           continue
        
        if contains_unsupported_numbers(
            original_text,
            improved_text,
        ):
            continue

        if contains_unsupported_terms(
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
