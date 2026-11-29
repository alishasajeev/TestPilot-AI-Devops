
import pytest

from backend.analyzer import analyze_requirement


def test_analyze_login_requirement():
    requirement = (
        "The user should be able to log in "
        "using a valid email and password."
    )

    result = analyze_requirement(requirement)

    assert "login" in result["identified_actions"]
    assert "should" in result["expected_behaviours"]


def test_analyze_conditions():
    requirement = (
        "If incorrect credentials are entered, "
        "the system should display an error."
    )

    result = analyze_requirement(requirement)

    assert "if" in result["identified_conditions"]


def test_empty_requirement():
    with pytest.raises(ValueError):
        analyze_requirement("")


def test_whitespace_requirement():
    with pytest.raises(ValueError):
        analyze_requirement("   ")


def test_action_is_not_duplicated():
    requirement = "The user can login and log in."

    result = analyze_requirement(requirement)

    assert result["identified_actions"].count("login") == 1
def test_analyze_multiple_actions():
    requirement = (
        "The user can login and submit the form."
    )

    result = analyze_requirement(requirement)

    assert "login" in result["identified_actions"]
    assert "submit" in result["identified_actions"]