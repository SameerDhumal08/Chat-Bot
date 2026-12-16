#Chatbot using a locally hosted Gemma LLM via Ollama.

from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma3:270m")

def bot(message):
    response = llm.invoke(message)
    return response.content

def main():

    while True:
        user_input = input("Ask me anything: ").strip().lower()
        if user_input == "exit":
            print("Exiting the chat. Goodbye!")
            break   
        print("Bot:", bot(user_input))

    user_input = input("Ask me anything: ")
    print("Bot:", bot(user_input))

if __name__ == "__main__":    
    main()
