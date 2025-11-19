import unittest

from prompt_agent import PromptAgent


class PromptAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = PromptAgent()

    def test_agent_flags_missing_fundamentals(self) -> None:
        report = self.agent.analyze("Help me with this.")

        self.assertLess(report.coverage, 0.5)
        self.assertLess(report.vagueness.score, 70)
        self.assertTrue(any("Add" in action for action in report.quick_actions))

    def test_agent_rewards_rich_prompt(self) -> None:
        prompt = """
        You are an AI infrastructure coach helping me evaluate GPU kernel tutorials.
        Context: I'm following the GPU MODE Master Roadmap and need to prioritize
        Triton vs CUDA next week for a 3-day sprint.
        Task: Compare Triton and CUDA resources, then deliver a table with columns
        (Resource, Focus area, Time, Outcome). Provide constraints: budget 8 hours,
        target outcome is a mini-report with a success metric of "confidence >= 0.8".
        Evaluate success based on whether I can implement a fused attention kernel demo.
        """
        report = self.agent.analyze(prompt)

        self.assertGreaterEqual(report.coverage, 0.7)
        self.assertGreaterEqual(report.vagueness.score, 70)
        self.assertIn(report.risk_level, {"low", "medium"})


if __name__ == "__main__":
    unittest.main()

