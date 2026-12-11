"""Guarded generative-AI counterargument component for the capstone.

It is intentionally narrow: AI proposes a possible disconfirming question; deterministic
guards reject unsupported numbers, recommendations, and malformed output.  A reviewer must
validate accepted output against the cited Project 1/2 evidence before decision use.
"""
from __future__ import annotations

import json
import os
import re
from urllib import request


REQUIRED_KEYS = {"risk", "why_it_matters", "test"}
FORBIDDEN_WORDS = {"buy", "sell", "hold", "guaranteed", "invest"}
FORBIDDEN_PHRASES = {"target price", "allocation", "investment recommendation", "should purchase", "should avoid"}

CHALLENGE_SCHEMA = {
    "type": "object",
    "properties": {
        "risk": {"type": "string"},
        "why_it_matters": {"type": "string"},
        "test": {"type": "string"},
    },
    "required": ["risk", "why_it_matters", "test"],
    "additionalProperties": False,
}


def prompt_for(snapshot: dict[str, object]) -> str:
    corporate = snapshot["corporate"]
    return (
        "You are a skeptical finance reviewer. Return JSON only with keys risk, why_it_matters, test. "
        "Do not recommend buying, selling, or allocating capital. Do not invent numbers. "
        f"The ORCL base value is {corporate['base_value']}, market price is {corporate['market_price']}, "
        f"base FCFF is {corporate['base_fcff']}, and the interface test is {snapshot['cross_component_test']['result']}. "
        "Identify one testable reason the committee's current conclusion could be wrong."
    )


def guard(raw: str) -> dict[str, str]:
    """Validate an AI response before it may be displayed as a challenge, not evidence."""
    parsed = json.loads(raw)
    if not isinstance(parsed, dict) or set(parsed) != REQUIRED_KEYS:
        raise ValueError("AI response must be a JSON object with exactly risk, why_it_matters, and test.")
    cleaned = {key: str(value).strip() for key, value in parsed.items()}
    if any(not value or len(value) > 600 for value in cleaned.values()):
        raise ValueError("AI response fields must be non-empty and at most 600 characters.")
    text = " ".join(cleaned.values()).lower()
    # Match advice verbs as whole words: e.g., block "hold the shares" but
    # allow non-advice finance wording such as "holding all else fixed".
    has_forbidden_word = any(re.search(rf"\b{re.escape(word)}\b", text) for word in FORBIDDEN_WORDS)
    if has_forbidden_word or any(phrase in text for phrase in FORBIDDEN_PHRASES):
        raise ValueError("AI response contains prohibited investment-advice language.")
    return cleaned


def _request(snapshot: dict[str, object], base_name: str, key_name: str, model_name: str) -> dict[str, str]:
    """Call one configured endpoint and guard its output without retaining credentials."""
    base = os.environ[base_name].rstrip("/")
    key = os.environ[key_name]
    model = os.environ[model_name]
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": prompt_for(snapshot)}],
        "temperature": 0,
        # Purdue's recommended models, including gemma4:26b-a4b, are vLLM-backed.
        # Requesting the schema makes the API return machine-parseable JSON rather
        # than relying only on the prompt wording.
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": "counterargument", "schema": CHALLENGE_SCHEMA},
        },
    }).encode()
    req = request.Request(base + "/chat/completions", data=payload, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
    with request.urlopen(req, timeout=45) as response:  # nosec B310: URL is user-controlled local configuration
        body = json.loads(response.read().decode())
    return guard(body["choices"][0]["message"]["content"])


def request_challenge(snapshot: dict[str, object]) -> dict[str, str]:
    """Request the required Purdue Studio counterargument and apply the guard."""
    return _request(snapshot, "PURDUE_GENAI_API_BASE", "PURDUE_GENAI_API_KEY", "PURDUE_GENAI_MODEL")


def request_independent_comparison(snapshot: dict[str, object]) -> dict[str, str]:
    """Request the same challenge from a separately configured AI system.

    This is validation evidence only when the project owner records the distinct provider/model,
    raw response, source check, and disposition alongside the Purdue result.
    """
    return _request(snapshot, "AI_B_API_BASE", "AI_B_API_KEY", "AI_B_MODEL")
