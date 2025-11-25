print("WhatsApp Chatbot Activated!")
print("Type 'bye' to exit.\n")

# Main loop
while True:
    
    # convert input to lowercase
    user = input("You: ").lower()   

    # Exit Condition
    if user == "bye":
        print("Bot: Bye! Take care!")
        break

    # Greetings
    elif user in ["hi", "hello", "hey"]:
        print("Bot: Hello! How can I help you today?")

    # Asking name
    elif "name" in user:
        print("Bot: I am a simple Python chatbot created using if-else!")

    # Asking about feelings
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking")

    # Time response (simple)
    elif "time" in user:
        print("Bot: I can't check the real time, but it's always a good time to code!")

    # Help
    elif "help" in user:
        print("Bot: Sure! You can ask me about:\n- greetings\n- my name\n- how I am feeling\n- 'time'\n- anything simple!")

    # Default fallback response
    else:
        print("Bot: Sorry, I didn't understand that. Try asking something simple!")

