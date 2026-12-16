import ollama

messages = []

def bot(message):

    messages.append({
          "role": "user", 
          "content": message
    })

    response = ollama.chat(
       #model="gemma3:270m",
        model="qwen2.5:3b",
        messages=messages
    )

    response_text = response.message.content

    messages.append({
              "role": "assistant", 
              "content": response_text
        })
    
    return response_text

def chat():
     while True:
             user_input = input("Ask me anything: ").strip().lower()
             if user_input == "exit":
                 print("Exiting the chat. Goodbye!")
                 break   
             print("Bot:", bot(user_input))
     

def main():
    chat()

if __name__ == "__main__":
    main()
