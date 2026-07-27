from evalbench.evaluators.exact import exact_match


def test_exact_match_passes():
    result = exact_match(
        actual="EvalBench is working",
        expected="EvalBench is working"
    )

    assert result["passed"] is True
    assert result["score"] == 1.0


def test_exact_match_ignores_case():
    result = exact_match(
        actual="evalbench is working",
        expected="EvalBench is working"
    )

    assert result["passed"] is True


def test_exact_match_fails():
    result = exact_match(
        actual="EvalBench might be working",
        expected="EvalBench is working"
    )

    assert result["passed"] is False
    assert result["score"] == 0.0