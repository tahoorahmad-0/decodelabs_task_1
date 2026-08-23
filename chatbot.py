responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Nice to meet you.",
    "hey": "Hey! Nice to meet you.",
    "how are you": "I am fine. Thank you for asking!",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "help": "You can say 'hello', 'hi', 'how are you', 'what is your name', or 'bye'.",
}


def get_response(user_input):
    clean_input = user_input.lower().strip()

    if clean_input == "bye":
        return "Goodbye!"

    return responses.get(
        clean_input,
        "Sorry, I don't understand."
    )
if __name__ == "__main__":
    print(get_response("hello"))
    print(get_response("how are you"))
    print(get_response("random question"))