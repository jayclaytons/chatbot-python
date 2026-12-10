slots = {}
def fill(msg):
    if "order" in msg and "pizza" in msg:
        slots["item"] = "pizza"
        return "How many pizzas?"
    if "quantity" not in slots and msg.isdigit():
        slots["quantity"] = int(msg)
        return f"Ordered {slots['quantity']} {slots['item']}"
    return "Tell me your order"
