
import asyncio
import json
import sys
from pathlib import Path

import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


MODEL = "qwen2.5:3b"

SERVER_FILE = Path(__file__).with_name("weather_server.py")

client = ollama.AsyncClient()

messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful assistant. "
            "Use the weather tool for current weather questions. "
            "Do not invent live weather information."
        )
    }
]


async def bot(user_input, session, mcp_tools):

    messages.append({
        "role": "user",
        "content": user_input
    })

    # Convert MCP tools into Ollama tool format
    ollama_tools = []

    for tool in mcp_tools:
        ollama_tools.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema
            }
        })

    # Ask Qwen whether it needs a tool
    response = await client.chat(
        model=MODEL,
        messages=messages,
        tools=ollama_tools
    )

    # Store assistant response
    messages.append(
        response.message.model_dump(exclude_none=True)
    )

    # Execute requested tools
    for tool_call in response.message.tool_calls or []:

        tool_name = tool_call.function.name
        arguments = tool_call.function.arguments

        print(f"\nCalling MCP tool: {tool_name}")

        result = await session.call_tool(
            tool_name,
            arguments=arguments
        )

        tool_result = "\n".join(
            item.text
            for item in result.content
            if hasattr(item, "text")
        )

        messages.append({
            "role": "tool",
            "content": tool_result,
            "name": tool_name
        })

    # Ask Qwen to generate the final answer
    if response.message.tool_calls:
        final_response = await client.chat(
            model=MODEL,
            messages=messages
        )

        messages.append(
            final_response.message.model_dump(exclude_none=True)
        )

        return final_response.message.content

    return response.message.content


async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_FILE)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Discover MCP tools
            tools_response = await session.list_tools()
            mcp_tools = tools_response.tools

            print("Connected to MCP Weather Server!")
            print("Available tools:", [t.name for t in mcp_tools])

            while True:

                user_input = input("\nAsk me anything: ").strip()

                if user_input.lower() == "exit":
                    print("Goodbye!")
                    break

                answer = await bot(
                    user_input,
                    session,
                    mcp_tools
                )

                print("Bot:", answer)


if __name__ == "__main__":
    asyncio.run(main())
