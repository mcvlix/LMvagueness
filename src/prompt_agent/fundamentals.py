from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable, Iterable, List, Sequence, Tuple


Detector = Callable[[str], Tuple[float, str]]


@dataclass(frozen=True)
class FundamentalCheck:
    name: str
    description: str
    detector: Detector
    recommendation: str

    @staticmethod
    def defaults() -> List["FundamentalCheck"]:
        return [
            FundamentalCheck(
                name="Persona & voice",
                description="Explicitly assign the assistant a role, POV, or expertise.",
                detector=_persona_detector,
                recommendation="Begin with “You are/Act as…” and capture tone or expertise.",
            ),
            FundamentalCheck(
                name="Task & deliverable",
                description="Define the concrete job-to-be-done and the expected artifact.",
                detector=_task_detector,
                recommendation="Use a strong verb + object, e.g., “Design a 3-step plan…”.",
            ),
            FundamentalCheck(
                name="Context & inputs",
                description="Share background, audience, constraints, or examples.",
                detector=_context_detector,
                recommendation="Add a short brief (who, what, why) before listing tasks.",
            ),
            FundamentalCheck(
                name="Constraints & guardrails",
                description="Spell out limits, banned scopes, budgets, timelines, etc.",
                detector=_constraint_detector,
                recommendation="Introduce requirements with “Must/Should/Do not…” statements.",
            ),
            FundamentalCheck(
                name="Output format",
                description="Describe the structure, style, or schema of the response.",
                detector=_format_detector,
                recommendation="Reference bullet counts, tables, JSON keys, or headings.",
            ),
            FundamentalCheck(
                name="Evaluation criteria",
                description="Clarify what success looks like or how work will be graded.",
                detector=_evaluation_detector,
                recommendation="Add “I’ll consider this successful if…” or scoring rules.",
            ),
            FundamentalCheck(
                name="Tools & resources",
                description="List documents, APIs, datasets, or constraints on tool usage.",
                detector=_resource_detector,
                recommendation="Link files (e.g., MASTER_ROADMAP.md) or describe accessible APIs.",
            ),
        ]


@dataclass(frozen=True)
class FundamentalResult:
    name: str
    met: bool
    score: float
    evidence: str
    recommendation: str


def evaluate_fundamentals(
    prompt: str, checks: Iterable[FundamentalCheck]
) -> Sequence[FundamentalResult]:
    prompt_clean = prompt.strip()
    results: List[FundamentalResult] = []
    for check in checks:
        score, evidence = check.detector(prompt_clean)
        results.append(
            FundamentalResult(
                name=check.name,
                met=score >= 0.5,
                score=round(score * 100, 1),
                evidence=evidence,
                recommendation=check.recommendation,
            )
        )
    return results


def _keyword_score(prompt: str, keywords: Sequence[str], label: str) -> Tuple[float, str]:
    prompt_lower = prompt.lower()
    hits = [kw for kw in keywords if kw in prompt_lower]
    score = min(1.0, len(hits) / max(1, len(keywords) / 2))
    evidence = f"{label}: {', '.join(hits)}" if hits else f"No {label.lower()} detected."
    return score, evidence


def _persona_detector(prompt: str) -> Tuple[float, str]:
    keywords = ("you are ", "act as", "take on the role", "from the perspective")
    return _keyword_score(prompt, keywords, label="Persona cues")


def _task_detector(prompt: str) -> Tuple[float, str]:
    verbs = (
        "build",
        "create",
        "design",
        "explain",
        "derive",
        "compare",
        "summarize",
        "evaluate",
        "implement",
        "debug",
        "research",
    )
    hits = []
    prompt_lower = prompt.lower()
    for verb in verbs:
        if re.search(rf"\b{verb}\b", prompt_lower):
            hits.append(verb)
    score = min(1.0, len(hits) / 3)
    evidence = f"Task verbs: {', '.join(hits)}" if hits else "No strong task verb found."
    return score, evidence


def _context_detector(prompt: str) -> Tuple[float, str]:
    keywords = ("context", "background", "audience", "scenario", "here is", "based on")
    keyword_score, evidence = _keyword_score(prompt, keywords, "Context cues")
    sentences = [s.strip() for s in re.split(r"[.!?\n]", prompt) if s.strip()]
    long_sentences = [s for s in sentences if len(s.split()) >= 12]
    length_bonus = min(0.4, len(long_sentences) * 0.1)
    score = min(1.0, keyword_score + length_bonus)
    if long_sentences and keyword_score < 0.3:
        evidence = (
            evidence
            + f" | Long descriptive sentences detected ({len(long_sentences)})."
        )
    return score, evidence


def _constraint_detector(prompt: str) -> Tuple[float, str]:
    keywords = (
        "must",
        "should not",
        "limit",
        "deadline",
        "budget",
        "within",
        "no more than",
        "avoid",
    )
    return _keyword_score(prompt, keywords, "Constraint cues")


def _format_detector(prompt: str) -> Tuple[float, str]:
    keywords = (
        "respond with",
        "return",
        "output",
        "format",
        "provide",
        "table",
        "bullets",
        "json",
    )
    return _keyword_score(prompt, keywords, "Formatting cues")


def _evaluation_detector(prompt: str) -> Tuple[float, str]:
    keywords = ("success", "score", "grade", "criteria", "definition of done", "metric")
    return _keyword_score(prompt, keywords, "Evaluation cues")


def _resource_detector(prompt: str) -> Tuple[float, str]:
    keywords = (
        "you can use",
        "refer to",
        "dataset",
        "api",
        "document",
        "appendix",
        "resource",
        "MASTER_ROADMAP.md".lower(),
        "LEARNING_MAP.md".lower(),
    )
    return _keyword_score(prompt, keywords, "Resource cues")

