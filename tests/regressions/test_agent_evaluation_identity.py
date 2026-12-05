from agents import AgentEvaluator

def test_evaluation_identity():
    evaluator = AgentEvaluator()
    assert evaluator.evaluate("z", "task", 0, expected=0, score=1)["expected"] == "0"
    evaluator.evaluate("a", "task", False, expected=False, score=1)
    assert [item["agent"] for item in evaluator.get_leaderboard()] == ["a", "z"]
