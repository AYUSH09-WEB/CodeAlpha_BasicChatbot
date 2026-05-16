print("========== BASIC CHATBOT ==========")
print("Hello! I am your chatbot.")
print("Type 'bye' to end the chat.\n")

# Function for chatbot replies
def chatbot_reply(message):

    message = message.lower()

    # Greeting messages
    if message == "hello":
        return "Hello! Welcome."

    elif message == "hi":
        return "Hi! How are you?"

    elif message == "good morning":
        return "Good Morning! Have a great day."

    elif message == "good night":
        return "Good Night! Take care."

    # Basic conversation
    elif message == "how are you":
        return "I am fine. Thanks for asking!"

    elif message == "what is your name":
        return "I am a simple  chatbot."

    elif message == "who created you":
        return "Ayush created me using Python."

    elif message == "what can you do":
        return "I can answer simple questions and chat with users."

    elif message == "help":
        return "You can say hello, ask my name, or chat with me."

    elif message == "favorite color":
        return "My favorite color is red."

    elif message == "thank you":
        return "You're welcome!"

    # Exit condition
    elif message == "bye":
        return "Goodbye! Have a nice day."

    # Default reply
    else:
        return "Sorry, I don't understand that."

# Main chatbot loop
while True:

    user_input = input("You : ")

    bot_response = chatbot_reply(user_input)

    print("Bot :", bot_response)

    if user_input.lower() == "bye":
        break

print("\nChat ended successfully.")

import os
os.system("pause")