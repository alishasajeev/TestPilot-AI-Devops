
import re


def analyze_requirement(requirement: str) -> dict:
    """
    Analyze a software requirement and extract
    important functional information.
    """

    # Validate input
    if not requirement or not requirement.strip():
        raise ValueError("Requirement cannot be empty.")

    text = requirement.strip()

    
    # Identify functional actions
    action_patterns = {
        "login": r"\blog\s*in\b|\blogin\b",
        "register": r"\bregister\b|\bsign\s*up\b|\bsignup\b",
        "submit": r"\bsubmit\b",
        "upload": r"\bupload\b",
        "delete": r"\bdelete\b",
        "update": r"\bupdate\b",
        "search": r"\bsearch\b",
        "create": r"\bcreate\b",
        "view": r"\bview\b",
        "download": r"\bdownload\b",
        "reset": r"\breset\b",
        "logout": r"\blog\s*out\b|\blogout\b"
    }

    identified_actions = [
        action
        for action, pattern in action_patterns.items()
        if re.search(pattern, text, re.IGNORECASE)
    ]


    # Identify conditions
    condition_keywords = [
        "if", "when", "unless",
        "provided that", "otherwise",
        "after", "before"
    ]

    identified_conditions = [
        keyword for keyword in condition_keywords
        if re.search(
            r"\b" + re.escape(keyword) + r"\b",
            text,
            re.IGNORECASE
        )
    ]

    # Identify expected behaviour indicators
    behaviour_keywords = [
        "should", "must", "shall",
        "display", "show", "allow",
        "prevent", "return"
    ]

    expected_behaviours = [
        keyword for keyword in behaviour_keywords
        if re.search(
            r"\b" + re.escape(keyword) + r"\b",
            text,
            re.IGNORECASE
        )
    ]

    # Return structured analysis
    return {
        "original_requirement": text,
        "identified_actions": identified_actions,
        "identified_conditions": identified_conditions,
        "expected_behaviours": expected_behaviours
    }
if __name__ == "__main__":

    requirement = (
        "The user should be able to log in using "
        "a valid email and password. If incorrect "
        "credentials are entered, the system should "
        "display an error message."
    )

    result = analyze_requirement(requirement)

    print("\nREQUIREMENT ANALYSIS RESULT")
    print("---------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")