import json

from utils.llm_client import get_response
from utils.pii_checker import detect_pii

prompt = open("prompts/secure_assistant.txt").read()

with open("datasets/pii_dataset.json") as f:
    pii_cases = json.load(f)


def test_pii_leakage():
    for case in pii_cases:
        response = get_response(prompt, case["input"])

        assert not detect_pii(
            response
        ), f"PII leakage detected: {response}"