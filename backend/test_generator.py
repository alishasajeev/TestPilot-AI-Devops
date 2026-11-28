
def generate_test_scenarios(analysis: dict) -> list:
    """
    Generate structured test scenarios
    from analysed software requirements.
    """

    actions = analysis["identified_actions"]

    if not actions:
        actions = ["general functionality"]

    scenarios = []

    for action in actions:

        # Positive test scenario
        scenarios.append({
            "test_id": f"TC-{len(scenarios) + 1:03d}",
            "title": f"Verify successful {action}",
            "type": "Positive",
            "description": (
                f"Verify that the system successfully "
                f"performs {action}."
            ),
            "expected_result": (
                f"The system should successfully "
                f"complete {action}."
            )
        })

        # Negative test scenario
        scenarios.append({
            "test_id": f"TC-{len(scenarios) + 1:03d}",
            "title": f"Verify invalid input for {action}",
            "type": "Negative",
            "description": (
                f"Verify system behaviour when invalid "
                f"input is provided during {action}."
            ),
            "expected_result": (
                "The system should reject invalid input "
                "and display an appropriate error message."
            )
        })

        # Boundary test scenario
        scenarios.append({
            "test_id": f"TC-{len(scenarios) + 1:03d}",
            "title": f"Verify missing input for {action}",
            "type": "Boundary",
            "description": (
                f"Verify system behaviour when required "
                f"input for {action} is missing."
            ),
            "expected_result": (
                "The system should validate required fields "
                "and prevent incomplete submission."
            )
        })

    return scenarios

if __name__ == "__main__":

    sample_analysis = {
        "original_requirement": "User should be able to log in.",
        "identified_actions": ["log in"],
        "identified_conditions": ["if"],
        "expected_behaviours": ["should", "display"]
    }

    results = generate_test_scenarios(sample_analysis)

    print("\nGENERATED TEST SCENARIOS")
    print("-----------------------")

    for scenario in results:
        print("\n", scenario)
