# CodeAlpha - Task 4: AlphaBot (Rule-Based Chatbot)

A modular, console-based Python chatbot featuring keyword-aware rule matching, real-time date/time utilities, and timestamped conversation transcript logging.

## Key Features
- **Smart Rule Matching:** Handles core greetings (`hello`, `how are you`, `bye`) even when embedded inside longer sentences.
- **Built-in Utilities:** Answers live queries about the current time and date.
- **Transcript Logging:** Records timestamped conversation history and exports it to a `.txt` file upon exit.
- **Clean Architecture:** Separates intent matching (`generate_reply`), file persistence (`save_transcript`), and the I/O loop (`run_chatbot`).

## Concepts Used
- Modular Python functions
- `if-elif-else` conditional branching with `any()` keyword checks
- `while` loops for continuous session flow
- `datetime` formatting and file handling

## How to Run
```bash
git clone https://github.com/kenenisabebe15-sudo/CodeAlpha_BasicChatbot.git
cd CodeAlpha_BasicChatbot
python chatbot.py
```

