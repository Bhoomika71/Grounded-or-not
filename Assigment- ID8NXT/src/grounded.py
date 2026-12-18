"""Small, explainable reference-grounding checker."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass

_STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "as", "at", "be", "because", "been", "before", "being", "below",
    "between", "both", "but", "by", "can", "did", "do", "does", "doing", "down",
    "during", "each", "few", "for", "from", "further", "had", "has", "have", "having",
    "he", "her", "here", "hers", "herself", "him", "himself", "his", "how", "i", "if",
    "in", "into", "is", "it", "its", "itself", "just", "me", "more", "most", "my",
    "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other",
    "our", "ours", "ourselves", "out", "over", "own", "same", "she", "should", "so",
    "some", "such", "than", "that", "the", "their", "theirs", "them", "themselves",
    "then", "there", "these", "they", "this", "those", "through", "to", "too", "under",
    "until", "up", "very", "was", "we", "were", "what", "when", "where", "which",
    "while", "who", "whom", "why", "will", "with", "you", "your", "yours",
}


@dataclass
class ClaimVerdict:
    claim: str
    verdict: str
    score: float
    matched_words: list[str]
    missing_words: list[str]

    def to_dict(self) -> dict:
        return asdict(self)


def split_claims(answer: str) -> list[str]:
    """Treat each sentence as one claim; blank/punctuation-only input yields no claims."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", answer.strip()) if part.strip()]


def content_words(text: str) -> list[str]:
    return [word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in _STOP_WORDS]


def check_claim(reference: str, claim: str, threshold: float = 0.75) -> ClaimVerdict:
    """Score claim content-word coverage against the whole reference.

    This is lexical overlap, not semantic entailment. Unknown/empty claims are
    marked UNCERTAIN so the checker does not claim support without evidence.
    """
    words = content_words(claim)
    reference_words = set(content_words(reference))
    if not words:
        return ClaimVerdict(claim, "UNCERTAIN", 0.0, [], [])
    matched = sorted(set(words) & reference_words)
    missing = sorted(set(words) - reference_words)
    score = len(matched) / len(set(words))
    verdict = "SUPPORTED" if score >= threshold else "NOT SUPPORTED"
    return ClaimVerdict(claim, verdict, round(score, 3), matched, missing)


def check_answer(reference: str, answer: str, threshold: float = 0.75) -> list[ClaimVerdict]:
    return [check_claim(reference, claim, threshold) for claim in split_claims(answer)]
