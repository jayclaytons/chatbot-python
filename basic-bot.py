def respond(msg):
    msg = msg.lower()
    if "hello" in msg: return "Hi!"
    if "bye" in msg: return "Goodbye!"
    return "I don't understand."
while True:
    user = input("You: ")
    if user == "exit": break
    print("Bot:", respond(user))
