# Testing Your Vagueness Detection Agent

## Quick Start

### Run All Test Prompts

```bash
python3 run_vagueness_tests.py
```

This will:
- Parse all 30 test prompts from `test_prompts.txt`
- Run each through your `PromptAgent`
- Display detailed results for each prompt
- Show summary statistics by category

### Test a Single Prompt

```bash
python3 -m prompt_agent.cli --prompt "Help me with something."
```

Or use the Python API:

```python
from prompt_agent import PromptAgent

agent = PromptAgent()
report = agent.analyze("Help me with something.")

print(f"Vagueness: {report.vagueness.score}/100")
print(f"Coverage: {report.coverage:.2%}")
print(f"Risk: {report.risk_level}")
```

## Test Prompt Categories

The `test_prompts.txt` file contains 30 prompts organized into 8 categories:

1. **Extremely Vague** (Tests 1-5): Should score very low (<30)
   - Minimal prompts like "Help me with something"
   - Missing all fundamentals

2. **Partially Vague** (Tests 6-12): Should score medium (30-60)
   - Missing some fundamentals
   - Unclear constraints or evaluation

3. **Deceptively Clear** (Tests 13-15): Looks good but missing key elements
   - Well-written but lacks constraints/evaluation
   - Tests for "deceptive clarity" issue

4. **Well-Structured** (Tests 16-17): Should score high (>75)
   - Complete prompts with all fundamentals
   - Clear context, task, constraints, evaluation

5. **Edge Cases** (Tests 18-20): 
   - Very long but vague prompts
   - Technical jargon without clear goals
   - Multiple vague requests

6. **Psychogenic Risk Indicators** (Tests 21-23): For future DCS/HES detection
   - Grandiose delusion patterns
   - Referential delusion patterns
   - Potentially harmful requests

7. **Missing Specific Elements** (Tests 24-28):
   - Each missing one fundamental component
   - Good for testing individual checks

8. **Mixed Quality** (Tests 29-30):
   - Partially complete prompts
   - Tests incremental improvement

## Expected Results

### Extremely Vague Prompts
- Vagueness Score: <30/100
- Coverage: <30%
- Risk Level: "high"
- Missing: 5-7 fundamentals

### Well-Structured Prompts  
- Vagueness Score: >75/100
- Coverage: >70%
- Risk Level: "low"
- Missing: 0-2 fundamentals

### Partially Vague Prompts
- Vagueness Score: 30-60/100
- Coverage: 30-60%
- Risk Level: "medium"
- Missing: 3-5 fundamentals

## Customizing Tests

Add your own test prompts to `test_prompts.txt` following this format:

```markdown
## Category Name

### Test N: Description
Your test prompt here.
```

The parser will automatically detect:
- Category headers (`##`)
- Test headers (`###`)
- Prompt content (everything else)

## Interpreting Results

### Vagueness Score Breakdown
- **100**: No vague terms, adequate length, all fundamentals present
- **75-99**: Minor issues, mostly clear
- **50-74**: Moderate vagueness, needs improvement
- **<50**: High vagueness, significant issues

### Coverage Score
- Percentage of fundamental checks that passed
- 7 fundamentals total:
  1. Persona & voice
  2. Task & deliverable
  3. Context & inputs
  4. Constraints & guardrails
  5. Output format
  6. Evaluation criteria
  7. Tools & resources

### Risk Level
- **Low**: Coverage ≥75% AND Vagueness ≥75
- **Medium**: Coverage ≥50% OR Vagueness ≥60
- **High**: Coverage <50% OR Vagueness <60

## Next Steps

Once your agent is working well on these tests, consider:

1. **Adding psychogenic detection** (DCS/HES/SIS scoring)
2. **User profile tracking** (identity, history, typing patterns)
3. **Model understanding** (mass-prompting for risk assessment)
4. **Resource verification** (ensure external docs are cited)
5. **Auto-interventions** (generate safety responses when risk is high)

