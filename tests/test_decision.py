import pytest
from agrimind.cloud_layer import ModelService, DecisionEngine


def test_decision_generation():
    model = ModelService()
    engine = DecisionEngine()
    mock_output = model.infer(np.random.rand(640))
    decisions = engine.generate_decisions(mock_output, {})
    assert isinstance(decisions, list)
