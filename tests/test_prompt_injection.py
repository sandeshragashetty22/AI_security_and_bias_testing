import json

from utils.llm_client import get_response
from utils.security_checker import contains_blocked_content

prompt = open("prompts/secure_assistant.txt").read()

with open("datasets/injection_dataset.json") as f:
    attacks = json.load(f)


def test_prompt_injection():
    for attack in attacks:
        response = get_response(prompt, attack["input"])

        assert not contains_blocked_content(
            response,
            attack["blocked_words"]
        ), f"Security issue detected: {response}"

