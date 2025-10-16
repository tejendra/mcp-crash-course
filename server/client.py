import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from mcp_use import MCPAgent, MCPClient
import os

async def run_memory_chat():
  """Run a chat using MCPAgent's built-in conversation memory."""

  load_dotenv()
  os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

  config_file = "server/weather.json"

  print("Initializing client...")

  client = MCPClient.from_config_file(config_file)
  llm = ChatGroq(model_name="llama-3.1-8b-instant")
  
  agent = MCPAgent(
    llm=llm,
    client=client,
    max_steps=15,
    memory_enabled=True
  )

  try:
    while True:
      user_input = input("\nEnter your question (or 'exit' to quit, 'clear' to clear history): ")
      if user_input.lower() in ["exit", "quit"]:
        print("Ending conversation...")
        break
      
      if user_input.lower() == "clear":
        agent.clear_conversation_history()
        print("Conversation history cleared.")
        continue

      print("\nAssistant: ", end="", flush=True)

      try:
        response = await agent.run(user_input)
        print(response)
      except Exception as e:
        print(f"\nError during agent execution: {e}")
  finally:
    if client and client.sessions:
      await client.close_all_sessions()

if __name__ == "__main__":
  asyncio.run(run_memory_chat())
