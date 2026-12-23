
import sys
from pathlib import Path
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_ollama import ChatOllama
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage, SystemMessage


MODEL = "qwen2.5:3b"

SERVER_FILE = Path(__file__).with_name("weather_server.py")

SYSTEM_PROMPT = (
    "You are a helpful assistant. "
    "Use the weather tool for current weather questions. "
    "Never invent live weather information."
)


# Store conversation history
conversation_history = {}


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Initialize local LLM
    llm = ChatOllama(
        model=MODEL,
        temperature=0
    )

    # Connect to MCP server
    client = MultiServerMCPClient({
        "weather": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [str(SERVER_FILE)]
        }
    })

    # Discover MCP tools
    tools = await client.get_tools()

    # Create LangGraph agent
    agent = create_react_agent(llm, tools)

    app.state.agent = agent

    print("Backend started successfully!")
    print("Available tools:", [tool.name for tool in tools])

    yield

    print("Backend shutting down!")


app = FastAPI(lifespan=lifespan)


# Allow React and Streamlit frontends
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class ChatRequest(BaseModel):
    session_id: str
    message: str


@app.get("/")
async def home():
    return {"message": "MCP Weather Chatbot API is running!"}


@app.post("/chat")
async def chat(request: ChatRequest):

    try:
        session_id = request.session_id

        # Create history for a new session
        if session_id not in conversation_history:
            conversation_history[session_id] = [
                SystemMessage(content=SYSTEM_PROMPT)
            ]

        history = conversation_history[session_id]

        history.append(
            HumanMessage(content=request.message)
        )

        # Invoke LangGraph agent
        response = await app.state.agent.ainvoke({
            "messages": history
        })

        # Save conversation history
        conversation_history[session_id] = response["messages"]

        # Get final assistant response
        bot_response = response["messages"][-1].content

        return {
            "session_id": session_id,
            "response": bot_response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
