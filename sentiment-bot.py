positive = ["good", "great", "love", "awesome"]
negative = ["bad", "hate", "terrible", "awful"]
def sentiment(msg):
    words = msg.lower().split()
    p = sum(w in positive for w in words)
    n = sum(w in negative for w in words)
    if p > n: return "positive"
    if n > p: return "negative"
    return "neutral"
