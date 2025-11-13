# Basic Chatbot Program

def chatbot():
    print("🤖 Hello! I am your simple chatbot. Type 'bye' to end the chat.\n")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == "hello":
            print("Bot: Hi! 😊")
        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif user_input == "bye":
            print("Bot: Goodbye! 👋 Have a nice day!")
            break
        elif user_input == "what is your name":
            print("Bot: I'm Chatty, your friendly bot! 🤖")
        elif user_input == "who created you":
            print("Bot: I was created by a Python programmer! 🐍")
        else:
            print("Bot: Sorry, I didn’t understand that. 😅")

# Run the chatbot
chatbot()
