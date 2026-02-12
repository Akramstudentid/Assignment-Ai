INTENTS = {
    "order_status": ["order", "track", "kaha"],
    "greeting": ["hello", "hi"],
    "abusive": ["stupid", "idiot"],
}

def classify_intent(message):
    message = message.lower()
    scores = {}

    for intent, keywords in INTENTS.items():
        score = sum(1 for word in keywords if word in message)
        scores[intent] = score

    best_intent = max(scores, key=scores.get)
    confidence = min(scores[best_intent] / 2, 1.0)

    return best_intent, confidence
