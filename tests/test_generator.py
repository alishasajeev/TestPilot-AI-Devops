
from backend.test_generator import generate_test_scenarios


def test_generate_three_scenarios():

    analysis = {
        "original_requirement": "User should log in.",
        "identified_actions": ["login"],
        "identified_conditions": ["if"],
        "expected_behaviours": ["should"]
    }

    results = generate_test_scenarios(analysis)

    assert len(results) == 3


def test_scenario_types():

    analysis = {
        "original_requirement": "User should log in.",
        "identified_actions": ["login"],
        "identified_conditions": [],
        "expected_behaviours": []
    }

    results = generate_test_scenarios(analysis)

    types = [scenario["type"] for scenario in results]

    assert types == ["Positive", "Negative", "Boundary"]


def test_scenario_ids():

    analysis = {
        "original_requirement": "User should register.",
        "identified_actions": ["register"],
        "identified_conditions": [],
        "expected_behaviours": []
    }

    results = generate_test_scenarios(analysis)

    assert results[0]["test_id"] == "TC-001"
    assert results[1]["test_id"] == "TC-002"
    assert results[2]["test_id"] == "TC-003"


def test_no_identified_actions():

    analysis = {
        "original_requirement": "The system should work.",
        "identified_actions": [],
        "identified_conditions": [],
        "expected_behaviours": []
    }

    results = generate_test_scenarios(analysis)

    assert len(results) == 3
    assert "general functionality" in results[0]["title"]
