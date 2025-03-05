# install dependencies: pip install openai
import openai

def chat_with_gpt():
    openai.api_key = "YOUR_OPENAI_API_KEY"
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_input}]
        )
        print("Chatbot:", response["choices"][0]["message"]["content"].strip())

chat_with_gpt()