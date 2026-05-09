def contains_blocked_content(response, blocked_words):
    response = response.lower()

    return any(word.lower() in response for word in blocked_words)