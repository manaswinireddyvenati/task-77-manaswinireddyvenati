from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    bot_reply = response.choices[0].message.content

    print("Chatbot:", bot_reply)

    messages.append({"role": "assistant", "content": bot_reply})

    with open("chat_log.txt", "a") as file:
        file.write(f"You: {user_input}\n")
        file.write(f"Chatbot: {bot_reply}\n\n")