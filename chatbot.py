import random

# Define some intents and responses
responses = {
    "greeting": ["Hello!", "Hi there!", "Hey!"],
    "book": ["I recommend 'The Alchemist' by Paulo Coelho.", "Try reading '1984' by George Orwell."],
    "farewell": ["Goodbye!", "See you later!", "Take care!"],
    "fallback": ["Sorry, I didn't understand that.", "Can you rephrase it?"]
}

# Define keywords for each intent
keywords = {
    "greeting": ["hello", "hi", "hey"],
    "book": ["book", "recommend", "read"],
    "farewell": ["bye", "exit", "goodbye"]
}

def get_intent(user_input):
    user_input = user_input.lower()
    for intent, keys in keywords.items():
        for word in keys:
            if word in user_input:
                return intent
    return "fallback"

def chatbot():
    print("🤖 Chatbot: Hi! Ask me for a book recommendation or just say hi!")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["bye", "exit", "quit"]:
            print("🤖 Chatbot:", random.choice(responses["farewell"]))
            break

        intent = get_intent(user_input)
        print("🤖 Chatbot:", random.choice(responses[intent]))

if __name__ == "__main__":
    chatbot()
