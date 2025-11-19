from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from typing import List, Sequence


AMBIGUOUS_TERMS = {
    "something",
    "somehow",
    "stuff",
    "things",
    "etc",
    "maybe",
    "probably",
    "kind",
    "sort",
    "various",
    "several",
    "nice",
    "good",
    "bad",
    "better",
    "worse",
    "thing",
    "optimize",
    "improve",
    "ASAP".lower(),
}

PLACEHOLDER_TERMS = {"tbd", "???", "lorem", "placeholder"}


@dataclass(frozen=True)
class VaguenessReport:
    score: float
    word_count: int
    vague_terms: Sequence[str]
    contributing_factors: Sequence[str]


def quantify_vagueness(prompt: str, missing: float = 0.0) -> VaguenessReport:
    text = prompt.lower()
    tokens = re.findall(r"[a-zA-Z']+", text)
    word_count = len(tokens)

    counter = Counter(tokens)
    vague_hits = _collect_hits(counter, AMBIGUOUS_TERMS)
    placeholder_hits = _collect_hits(counter, PLACEHOLDER_TERMS)

    score = 100.0
    factors: List[str] = []

    if vague_hits:
        penalty = sum(vague_hits.values()) * 1.5
        score -= penalty
        factors.append(
            f"Ambiguous terms ({', '.join(list(vague_hits)[:5])}) contributed -{penalty:.1f}."
        )

    if placeholder_hits:
        penalty = sum(placeholder_hits.values()) * 4
        score -= penalty
        factors.append(
            f"Placeholder tokens ({', '.join(placeholder_hits)}) contributed -{penalty:.1f}."
        )

    if word_count < 80:
        penalty = (80 - word_count) * 0.4
        score -= penalty
        factors.append(f"Short brief (<80 words) contributed -{penalty:.1f}.")

    if missing > 0:
        penalty = missing * 40
        score -= penalty
        factors.append(f"Missing fundamentals contributed -{penalty:.1f}.")

    score = max(0.0, min(100.0, score))

    vague_terms = list(vague_hits.keys()) + list(placeholder_hits.keys())

    if not factors:
        factors.append("Prompt supplied adequate detail for this heuristic check.")

    return VaguenessReport(
        score=round(score, 1),
        word_count=word_count,
        vague_terms=vague_terms,
        contributing_factors=factors,
    )


def _collect_hits(counter: Counter, terms: Sequence[str]) -> Counter:
    hits = Counter()
    for term in terms:
        if counter[term]:
            hits[term] = counter[term]
    return hits

