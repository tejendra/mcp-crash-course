import asyncio
import nest_asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

nest_asyncio.apply() # Needed to run interactive python

async def main():
  server_params = StdioServerParameters(
    command="python",
    args=["server.py"]
  )

  async with stdio_client(server_params) as (read_stream, write_stream):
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