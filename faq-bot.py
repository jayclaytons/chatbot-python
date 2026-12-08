faq = {
    "hours": "We are open 9am–5pm.",
    "price": "Plans start at $10/month.",
    "refund": "Full refund within 30 days."
}
def answer(q):
    for k, v in faq.items():
        if k in q.lower(): return v
    return "Please contact support."
