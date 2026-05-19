rules = {
    ("hello", "hi", "hey", "howdy"):           "Hi there! How can I help you?",
    ("how are you", "how do you do",
     "how are you doing", "you ok"):            "I'm fine, thanks! How about you?",
    ("what is your name", "who are you",
     "what are you"):                           "I'm a simple rule-based chatbot!",
    ("what can you do", "help",
     "what do you know"):                       "I can chat a little! Try greeting me or asking how I am.",
    ("bye", "goodbye", "see you",
     "see ya", "later", "quit", "exit"):        "Goodbye! Have a great day!",
    ("good morning",):                          "Good morning! Hope your day goes well!",
    ("good night",):                            "Good night! Sleep well!",
    ("thank you", "thanks", "thx"):             "You're welcome!",
    ("yes",):                                   "Great!",
    ("no",):                                    "Okay, no problem!",
}

EXIT_INPUTS = {"bye", "goodbye", "see you", "see ya", "later", "quit", "exit"}

def get_reply(user_input):
    text = user_input.strip().lower()
    for triggers, reply in rules.items():
        if text in triggers:
            return reply
    return "Sorry, I don't understand that. Try saying hello!"

def main():
    print("=" * 36)
    print("       Simple Rule-Based Chatbot")
    print("  (type 'bye' or 'quit' to exit)")
    print("=" * 36)
    while True:
        user = input("You: ").strip()
        if not user:
            continue
        reply = get_reply(user)
        print(f"Bot: {reply}")
        if user.strip().lower() in EXIT_INPUTS:
            break

if __name__ == "__main__":
    main()
