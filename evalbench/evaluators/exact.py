def exact_match(
    actual: str,
    expected: str,
    case_sensitive: bool = False
) -> dict:
    actual_clean = actual.strip()
    expected_clean = expected.strip()

    if not case_sensitive:
        actual_clean = actual_clean.casefold()
        expected_clean = expected_clean.casefold()

    passed = actual_clean == expected_clean

    return {
        "evaluator": "exact_match",
        "score": 1.0 if passed else 0.0,
        "passed": passed,
        "actual": actual,
        "expected": expected
    }