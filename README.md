#Chat Bot

# Local LLM Chatbot using Ollama & LangChain

## Overview

This project demonstrates how to build a chatbot using locally running Large Language Models (LLMs) with **Ollama** and **Python**.

I have implemented the chatbot using two different approaches:

1. Direct integration with the Ollama Python library.
2. Integration using LangChain with `langchain_ollama`.

The project uses the **Gemma 3 (270M)** model, which runs locally on my machine through Ollama.

No external LLM API key is required for local inference.

## Technologies Used

- Python
- Ollama
- Gemma 3 (270M)
- LangChain
- langchain-ollama
- uv (Python package and project manager)

## Project Implementations

### 1. Direct Ollama Integration

Used the official Ollama Python library to communicate directly with the locally running Gemma model.

**Key concepts:**
- Connecting Python with Ollama.
- Sending user messages using `ollama.chat()`.
- Processing LLM responses.
- Building an interactive chatbot.

### 2. LangChain + Ollama Integration

Used LangChain's `ChatOllama` wrapper to interact with the local Gemma model.

**Key concepts:**
- Initializing the local LLM using `ChatOllama`.
- Sending prompts using `.invoke()`.
- Extracting responses using `.content`.
- Understanding how LangChain integrates with local LLMs.

## Architecture

```text
             User Input
                 |
                 v
          Python Chatbot
                 |
          +------+------+
          |             |
          v             v
    Direct Ollama    LangChain
     Integration     Integration
          |             |
          v             v
      ollama.chat()  ChatOllama
          |             |
          +------+------+
                 |
                 v
          Ollama Runtime
                 |
                 v
           Gemma 3 (270M)
                 |
                 v
          Generated Response
```

## Screenshots

### 1. Ollama Model Running Locally

<img width="651" height="231" alt="image" src="https://github.com/user-attachments/assets/2beba57f-93d5-46ca-95ac-092c03032d83" />

### 2. Direct Ollama Chatbot

<img width="1810" height="922" alt="image" src="https://github.com/user-attachments/assets/e8d30a2b-704f-4935-b11e-3bfff4bf9599" />

### 3. LangChain Ollama Chatbot

<img width="1719" height="923" alt="image" src="https://github.com/user-attachments/assets/01343d91-1f3c-4eca-8275-bd3ee34c004a" />

### 4. Connected to Weather MCP to get real time weather

<img width="1832" height="921" alt="image" src="https://github.com/user-attachments/assets/ceccd168-caee-4abc-9a12-1d85d14ff639" />

<img width="761" height="702" alt="image" src="https://github.com/user-attachments/assets/8f5b3f7c-b0b1-47c4-bb27-54f90307d244" />

### 5. Frontend using Streamlite

<img width="1890" height="954" alt="image" src="https://github.com/user-attachments/assets/20c52b28-58e7-495d-bf29-fd0e0d95b7cb" />

### 6. Frontend using ReactJs

<<img width="1395" height="907" alt="image" src="https://github.com/user-attachments/assets/cc5bd4f5-7212-470b-bd8e-31173dc62908" />


## How to Run the Project

### Step 1: Install dependencies

```bash
uv sync
```

### Step 2: Verify Ollama model

```bash
ollama list
```

Make sure `gemma3:270m` is available.

### Step 3: Run Direct Ollama Chatbot

```bash
uv run python ollama_basic.py
```

### Step 4: Run LangChain Ollama Chatbot

```bash
uv run python src/my_project/chat_bot.py
```

*Adjust the script paths if your project files are organized differently.*

## What I Learned

- Understanding local LLMs and Ollama.
- Running Gemma models locally.
- Connecting Python applications with Ollama.
- Difference between direct Ollama integration and LangChain.
- Understanding LangChain's `ChatOllama` wrapper.
- Building a basic interactive AI chatbot.

## Future Enhancements

- Add conversation memory.
- Implement streaming responses.
- Add custom system prompts.
- Integrate Retrieval-Augmented Generation (RAG).
- Build a web-based chatbot interface.

---

**Project:** Local LLM Chatbot  
**Focus:** Learning and experimenting with Local LLMs, Ollama, Python, and LangChain.
