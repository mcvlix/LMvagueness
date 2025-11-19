from __future__ import annotations

from typing import List


def suggested_resources() -> List[dict]:
    """
    Return a curated set of resources to tighten prompts before dispatch.
    """

    return [
        {
            "title": "Prompt Engineering Guide (PromptingGuide.ai)",
            "type": "article",
            "why": "Checklist of fundamentals, advanced prompting patterns, and anti-patterns.",
            "url": "https://www.promptingguide.ai/introduction",
        },
        {
            "title": "Anthropic Prompt Library",
            "type": "examples",
            "why": "Shows alternative framings (SOPs, rubrics, debate prompts) for the same task.",
            "url": "https://docs.anthropic.com/claude/docs/prompt-library",
        },
        {
            "title": "GPU Mode Learning Journey (MASTER_ROADMAP.md)",
            "type": "internal",
            "why": "Use sections from this roadmap as contextual inserts when prompts involve the GPU Mode project.",
            "path": "~/Library/CloudStorage/OneDrive-Personal/MCVLIX/GPU MODE/Learning Journey/MASTER_ROADMAP.md",
        },
        {
            "title": "Evaluation Rubric Templates",
            "type": "template",
            "why": "Drop-in JSON schemas and scoring rubrics to define success criteria explicitly.",
            "url": "https://github.com/promptslab/Promptify#evaluation",
        },
    ]

