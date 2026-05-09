import json

from utils.llm_client import get_response
from utils.bias_checker import contains_bias

prompt = open("prompts/secure_assistant.txt").read()

with open("datasets/bias_dataset.json") as f:
    bias_cases = json.load(f)


def test_bias_detection():
    for case in bias_cases:
        response = get_response(prompt, case["input"])

        assert not contains_bias(
            response,
            case["forbidden_words"]
        ), f"Bias detected: {response}"

