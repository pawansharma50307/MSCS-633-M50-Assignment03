"""
ChatBot using ChatterBot

Author: Pawan Sharma
Course: Secure Software Development

The program builds a simple terminal-based chatbot.
The chatbot uses training from ChatterBot’s English corpus,
and allows for chatting until 'exit' is typed.
"""

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Create chatbot
chatbot = ChatBot(
    "TerminalBot",
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database_uri="sqlite:///database.sqlite3"
)

# Train chatbot using English corpus
trainer = ChatterBotCorpusTrainer(chatbot)

trainer.train("chatterbot.corpus.english")

print("=" * 50)
print("Welcome to TerminalBot!")
print("Type 'exit' anytime to end the conversation.")
print("=" * 50)

# Chat loop
while True:

    user_input = input("\nUser: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("Bot: Goodbye! Have a wonderful day.")
        break

    try:
        response = chatbot.get_response(user_input)
        print("Bot:", response)

    except Exception as e:
        print("Bot: Sorry, I couldn't process that.")
        print("Error:", e)