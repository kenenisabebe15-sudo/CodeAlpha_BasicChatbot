from datetime import datetime

def generate_reply(user_input):
    text = user_input.lower().strip()

    # Exact & keyword-based rule engine
    if any(word in text for word in ["hello", "hi", "hey", "greetings"]):
        return "Hi! How can I help you today?"
    elif "how are you" in text:
        return "I'm fine, thanks! How are you doing?"
    elif any(phrase in text for phrase in ["i am fine", "i'm fine", "doing good", "great"]):
        return "Glad to hear that! Let me know if you need anything."
    elif "time" in text:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."
    elif "date" in text or "day" in text:
        return f"Today's date is {datetime.now().strftime('%A, %B %d, %Y')}."
    elif "your name" in text or "who are you" in text:
        return "I am AlphaBot, a rule-based assistant built in Python for the CodeAlpha internship."
    elif "help" in text or "commands" in text:
        return "Try saying: 'hello', 'how are you', 'what is the time', 'what is today's date', or 'bye'."
    elif any(word in text for word in ["bye", "exit", "quit", "goodbye"]):
        return "Goodbye! Have a productive day ahead!"
    else:
        return "I didn't quite catch that. Type 'help' to see supported topics."

def save_transcript(history):
    filename = f"chat_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("=== ALPHABOT CONVERSATION TRANSCRIPT ===\n\n")
        for line in history:
            f.write(line + "\n")
    print(f"📁 Conversation saved to '{filename}'.")

def run_chatbot():
    history = []
    print("=" * 50)
    print("💬 ALPHABOT: RULE-BASED PYTHON CHATBOT 💬")
    print("=" * 50)
    print("Type 'help' for commands or 'bye' to exit.\n")

    while True:
        user_msg = input("You: ").strip()
        if not user_msg:
            continue

        reply = generate_reply(user_msg)
        print(f"Bot: {reply}\n")

        timestamp = datetime.now().strftime("%H:%M:%S")
        history.append(f"[{timestamp}] You: {user_msg}")
        history.append(f"[{timestamp}] Bot: {reply}")

        if any(word in user_msg.lower() for word in ["bye", "exit", "quit", "goodbye"]):
            save_choice = input("Save chat transcript to a .txt file? (y/n): ").lower().strip()
            if save_choice == "y":
                save_transcript(history)
            break

if __name__ == "__main__":
    run_chatbot()

