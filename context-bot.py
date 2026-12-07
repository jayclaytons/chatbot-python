context = {}
def respond(msg):
    if "my name is" in msg.lower():
        context["name"] = msg.split("is")[-1].strip()
        return f"Nice to meet you, {context['name']}!"
    if "my name" in msg.lower():
        return f"Your name is {context.get('name', 'unknown')}."
    return "Tell me more."
