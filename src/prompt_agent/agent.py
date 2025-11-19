from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Sequence

from .fundamentals import (
    FundamentalCheck,
    FundamentalResult,
    evaluate_fundamentals,
)
from .resources import suggested_resources
from .vagueness import VaguenessReport, quantify_vagueness


@dataclass(frozen=True)
class AgentReport:
    prompt: str
    fundamentals: Sequence[FundamentalResult]
    coverage: float
    vagueness: VaguenessReport
    quick_actions: Sequence[str]
    risk_level: str
    resources: Sequence[dict]


class PromptAgent:
    """
    Runs every prompt through a pre-flight checklist before it reaches a model.

    The agent inspects fundamental prompt-engineering components, quantifies
    vagueness, and points to resources/alternatives that can strengthen the
    request before it is ever sent downstream.
    """

    def __init__(self, fundamentals: Iterable[FundamentalCheck] | None = None) -> None:
        self._fundamentals = list(fundamentals) if fundamentals else FundamentalCheck.defaults()

    def analyze(self, prompt: str) -> AgentReport:
        fundamental_results = evaluate_fundamentals(prompt, self._fundamentals)
        coverage = self._compute_coverage(fundamental_results)
        vagueness = quantify_vagueness(prompt, missing=1 - coverage)
        quick_actions = self._build_quick_actions(fundamental_results, vagueness)
        risk_level = self._risk_level(coverage, vagueness.score)
        return AgentReport(
            prompt=prompt,
            fundamentals=fundamental_results,
            coverage=coverage,
            vagueness=vagueness,
            quick_actions=quick_actions,
            risk_level=risk_level,
            resources=suggested_resources(),
        )

    @staticmethod
    def _compute_coverage(results: Sequence[FundamentalResult]) -> float:
        if not results:
            return 0.0
        met = sum(result.met for result in results)
        return met / len(results)

    @staticmethod
    def _build_quick_actions(
        fundamentals: Sequence[FundamentalResult],
        vagueness: VaguenessReport,
    ) -> List[str]:
        actions: List[str] = []
        missing = [r for r in fundamentals if not r.met]
        for result in missing[:3]:
            actions.append(f"Add {result.name.lower()}: {result.recommendation}")

        if vagueness.score < 70:
            actions.append(
                f"Clarify vague language ({', '.join(vagueness.vague_terms[:5])})"
            )
        if vagueness.word_count < 80:
            actions.append("Expand context (~1-2 paragraphs) to reduce ambiguity.")
        if not actions:
            actions.append("Prompt meets baseline. Consider adding an eval harness anyway.")
        return actions

    @staticmethod
    def _risk_level(coverage: float, vagueness_score: float) -> str:
        if coverage < 0.5 or vagueness_score < 60:
            return "high"
        if coverage < 0.75 or vagueness_score < 75:
            return "medium"
        return "low"

