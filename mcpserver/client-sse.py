import asyncio
import nest_asyncio
from mcp import ClientSession
from mcp.client.sse import sse_client

nest_asyncio.apply() # Needed to run interactive python

"""
Make sure:
1. The server is running before running this script.
2. The server is configured to use SSE transport.
3. The server is listening on port 8000.

To run the server:
uv run server.py
"""

async def main():
  async with sse_client("http://localhost:8000/sse") as (read_stream, write_stream):
    async with ClientSession(read_stream, write_stream) as session:
      await session.initialize()

      tools_result = await session.list_tools()
      print("Available tools:")
      for tool in tools_result.tools:
        print(f"- {tool.name}: {tool.description}")
      
      result = await session.call_tool("get_alerts", arguments)

      print("\nWeather Alerts Result:\n")
      print(result.content[0].text)

if __name__ == "__main__":
  state_code = input("Enter a two-letter US state code (e.g., CA, TX): ").strip().upper()
  arguments = {"state": state_code}

  try:
    asyncio.run(main())
  except KeyboardInterrupt:
    print("Client stopped.")