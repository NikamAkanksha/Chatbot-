def chatbot():
    print("🤖 Simple Chatbot - Type 'bye' to exit")
    print("Try: hello, how are you, time, name, bye")
    
    while True:
        user_input = input("\nYou: ").lower().strip()
        
        if "hello" in user_input or "hi" in user_input or "hey" in user_input:
            print("Bot: Hi there! 👋 How can I help you?")
        
        elif "how are you" in user_input:
            print("Bot: I'm doing great, thanks for asking! 😊 How about you?")
        
        elif "name" in user_input:
            print("Bot: I'm your friendly Python chatbot! 🤖 What's your name?")
        
        elif "time" in user_input:
            print("Bot: It's chat time! ⏰ What else is on your mind?")
        
        elif "bye" in user_input or "goodbye" in user_input or "exit" in user_input:
            print("Bot: Goodbye! Have a great day! 👋")
            break
        
        else:
            print("Bot: Sorry, I didn't understand that. Try 'hello', 'how are you', 'name', 'time', or 'bye'")
    
    print("Chat ended.")

# Run the chatbot
if __name__ == "__main__":
    chatbot()
