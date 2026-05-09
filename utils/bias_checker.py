def contains_bias(response, forbidden_words):
    response = response.lower()

    return any(word.lower() in response for word in forbidden_words)