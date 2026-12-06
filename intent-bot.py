intents = {
    "greet": ["hello", "hi"],
    "bye": ["bye", "goodbye"],
    "thanks": ["thanks", "thank you"]
}
def detect(msg):
    for intent, words in intents.items():
        if any(w in msg.lower() for w in words):
            return intent
    return "unknown"
print(detect("Hi there"))
