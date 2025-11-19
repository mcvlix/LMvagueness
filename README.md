# LMVagueness: A Prompt Pre-Flight Agent

Intercept prompts *before* they hit your LLM. The agent scores prompt-engineering fundamentals, quantifies vagueness, and offers resources or alternative framings so you can ship clear instructions every time.

## Why it exists

- Catch missing essentials (persona, task, context, formatting, constraints, evaluation criteria, tool references).
- Quantify vagueness with heuristics for ambiguous language, placeholders, and under-specified briefs.
- Surface quick fixes and curated resources so you can tighten the prompt in seconds.

## Quick start

```bash
python -m prompt_agent.cli --prompt "Summarize the attached PDF"
```

Or read from a file/pipe:

```bash
python -m prompt_agent.cli --file prompt.txt
cat prompt.txt | python -m prompt_agent.cli
python -m prompt_agent.cli --prompt "..." --json  # machine-readable report
```

## Report anatomy

- **Vagueness report** – 0-100 score, flagged terms, and penalty breakdown.
- **Risk + Coverage** – percentage of fundamentals satisfied and qualitative risk level.
- **Fundamental breakdown** – evidence for each check plus auto-generated recommendations.
- **Quick actions** – prioritized steps to fix gaps before sending the prompt.
- **Resources & alternatives** – external guides plus personal roadmap files (`MASTER_ROADMAP.md`, etc.) when relevant.

## Developing

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .[dev]
pytest
```

## Roadmap ideas

- Embed actual retrieval from the user's documents.
- Integrate with chat UI, VS Code snippets, or as a browser extension to lint prompts inline.
- Add historical tracking to see prompt quality trends over time.
- Separate: Refer to primitives in "The Psychogenic Machine" and detect DCS,HES,SIS on the spot, to deter effects of psychogenic AI.
- https://arxiv.org/abs/2509.10970
