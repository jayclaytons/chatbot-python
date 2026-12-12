state = {"step": None}
def respond(msg):
    if state["step"] is None:
        if "buy" in msg:
            state["step"] = "ask_item"
            return "What would you like to buy?"
    elif state["step"] == "ask_item":
        state["item"] = msg
        state["step"] = None
        return f"Added {msg} to cart."
    return "How can I help?"
