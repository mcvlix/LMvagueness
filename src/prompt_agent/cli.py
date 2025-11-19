from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path
from typing import Any, Sequence

from .agent import PromptAgent
from .fundamentals import FundamentalResult
from .vagueness import VaguenessReport


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Pre-flight prompt agent: tighten prompts before sending them to an LLM.",
    )
    parser.add_argument("--prompt", help="Prompt text. Overrides stdin/file if supplied.")
    parser.add_argument(
        "--file", type=Path, help="Path to a file containing the prompt text."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit the full report as JSON (machine-readable).",
    )

    args = parser.parse_args(argv)

    prompt = _load_prompt(args.prompt, args.file)
    if not prompt.strip():
        parser.error("Provide --prompt, --file, or pipe text via stdin.")

    agent = PromptAgent()
    report = agent.analyze(prompt)

    if args.json:
        json.dump(asdict(report), sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        _render_text(report)

    return 0


def _load_prompt(prompt: str | None, file_path: Path | None) -> str:
    if prompt:
        return prompt
    if file_path:
        return file_path.read_text()
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def _render_text(report) -> None:
    print("=== Prompt Pre-Flight Checklist ===")
    print(
        f"Risk: {report.risk_level.upper()} | Fundamentals: {report.coverage * 100:.0f}%"
        f" | Vagueness: {report.vagueness.score}/100 ({report.vagueness.word_count} words)"
    )
    print("\nFundamentals:")
    for item in report.fundamentals:
        _print_fundamental(item)

    print("\nVagueness diagnostics:")
    _print_vagueness(report.vagueness)

    print("\nQuick actions before sending:")
    for action in report.quick_actions:
        print(f"- {action}")

    print("\nResources & alternatives:")
    for resource in report.resources:
        locator = resource.get("url") or resource.get("path", "")
        print(f"- {resource['title']} ({resource['type']}): {resource['why']} {locator}")


def _print_fundamental(result: FundamentalResult) -> None:
    icon = "✅" if result.met else "⚠️"
    print(f"- {icon} {result.name} ({result.score:.0f}%): {result.evidence}")
    if not result.met:
        print(f"    ↳ {result.recommendation}")


def _print_vagueness(report: VaguenessReport) -> None:
    for factor in report.contributing_factors:
        print(f"- {factor}")
    if report.vague_terms:
        print(f"- Flagged terms: {', '.join(report.vague_terms)}")


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

