import random

print("🤖 Mini AI Chatbot Started!")
print("Type 'exit' to stop.\n")

user_name = ""

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! 👋")
        break

    elif "hello" in user_input or "hi" in user_input or "سلام" in user_input:
        print("Bot: Hello! What is your name?")

    elif "my name is" in user_input:
        user_name = user_input.replace("my name is", "").strip()
        print(f"Bot: Nice to meet you {user_name}!")

    elif "how old are you" in user_input:
        print("Bot: I am just a program, I don't have age 😄")

    elif "your name" in user_input:
        print("Bot: I am MiniAI, your offline assistant.")

    else:
        responses = [
            "Interesting...",
            "Tell me more.",
            "I see.",
            "Can you explain that?"
        ]
        print("Bot:", random.choice(responses))