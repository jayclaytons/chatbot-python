def respond(msg):
    if "help" in msg.lower():
        return "Try: order, refund, hours"
    if "refund" in msg.lower():
        return "Refunds take 5–7 days."
    return "Sorry, I didn't get that. Type 'help' for options."
