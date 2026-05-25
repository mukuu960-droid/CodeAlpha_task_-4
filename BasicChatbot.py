# Basic Rule-Based Chatbot
# Concepts: if-elif, functions, loops, input/output

BOT_NAME = "ChatBot"

# dictionary: keyword → reply mapping
RESPONSES = {
    ("hello", "hi", "hey", "good morning", "good evening"):
        f"Hey there! 👋 I'm {BOT_NAME}. How can I help you?",

    ("how are you", "how are you doing", "how do you feel", "you good"):
        "I'm doing great, thanks for asking! 😊",

    ("what is your name", "who are you", "your name"):
        f"I'm {BOT_NAME}, your simple Python chatbot!",

    ("what can you do", "help", "commands"):
        "I can reply to greetings, answer basic questions, tell a joke, and say goodbye!",

    ("tell me a joke", "joke", "say something funny"):
        "Why do Python programmers prefer dark mode? Because light attracts bugs! 🐛",

    ("what time is it", "current time", "time"):
        "__TIME__",   # placeholder — handled separately in get_response()

    ("bye", "goodbye", "exit", "quit", "see you"):
        f"Goodbye! Have a great day! 👋",
}

EXIT_KEYWORDS = {"bye", "goodbye", "exit", "quit", "see you"}


def get_response(user_input):
    text = user_input.lower().strip()  # normalize input to lowercase

    # handle time separately since it needs a live value
    if any(k in text for k in ("what time is it", "current time", "time")):
        from datetime import datetime
        return f"Current time is {datetime.now().strftime('%I:%M %p')}."

    # if-elif: check each keyword group and return matching reply
    for keywords, reply in RESPONSES.items():
        if any(keyword in text for keyword in keywords):
            return reply

    # default reply if no match found
    return "Hmm, I didn't quite get that. Try asking something else! 🤔"


def is_exit(user_input):
    # function: check if user wants to quit
    return any(word in user_input.lower().strip() for word in EXIT_KEYWORDS)


def run_chatbot():
    print("=" * 42)
    print(f"   Welcome to {BOT_NAME}!")
    print("   Type 'bye' to exit.")
    print("=" * 42 + "\n")

    # loop: keep chatting until user says goodbye
    while True:
        user_input = input("You   : ").strip()

        if not user_input:
            print(f"{BOT_NAME}: Please type something!\n")
            continue

        reply = get_response(user_input)  # function call
        print(f"{BOT_NAME}: {reply}\n")

        if is_exit(user_input):  # if-elif: stop loop on exit keyword
            break


if __name__ == "__main__":
    run_chatbot()
