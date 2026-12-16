# Direct Ollama Chatbot: A Python chatbot that communicates directly with a locally running Gemma 3 LLM using the Ollama Python library
# ollama = Direct communication with local Ollama.

import ollama

def bot(message):
    response = ollama.chat(
        model="gemma3:270m",
        messages=[
            {"role": "user", "content": message}
        ]
    )
    return response["message"]["content"]

def main():
    user_input = input("Ask me anything: ")
    print("Bot:", bot(user_input))

if __name__ == "__main__":
    main()
