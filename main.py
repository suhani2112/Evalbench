from evalbench.ollama_client import generate_response
from evalbench.evaluators.exact import exact_match


def main():
    prompt = "Reply with exactly: EvalBench is working"
    expected_answer = "EvalBench is working"

    print("\nStarting EvalBench evaluation...\n")

    model_result = generate_response(
        prompt=prompt,
        model="qwen2.5:1.5b"
    )

    if not model_result["success"]:
        print(f"Error: {model_result['error']}")
        return

    evaluation = exact_match(
        actual=model_result["response"],
        expected=expected_answer
    )

    status = "PASS" if evaluation["passed"] else "FAIL"

    print(f"Model: {model_result['model']}")
    print(f"Prompt: {prompt}")
    print(f"Expected: {expected_answer}")
    print(f"Actual: {model_result['response']}")
    print(f"Score: {evaluation['score']}")
    print(f"Status: {status}")
    print(f"Latency: {model_result['latency_ms']} ms")
    print(f"Tokens: {model_result['output_tokens']}")


if __name__ == "__main__":
    main()