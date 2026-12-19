responses = {
    "hello": "Hello! Welcome!",
    "hi": "Hi there!",
    "how are you": "I'm doing great! How are you?",
    "what is your name": "I'm your Python chatbot.",
    "who created you": "I was created using Python.",
    "what can you do": "I can chat and answer basic questions.",
    "thank you": "You're welcome!",
    "good morning": "Good morning! Have a great day!"
}

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input in ["bye", "exit", "quit"]:
        print("Chatbot: Goodbye!")
        break

    if user_input in responses:
        print("Chatbot:", responses[user_input])
    else:
        print("Chatbot: Sorry, I don't understand that.")