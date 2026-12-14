import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    params = StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            print([t.name for t in (await session.list_tools()).tools])
            result = await session.call_tool("get_document",arguments={"documentId":"02"})
            if result.isError:
                raise ValueError("TOOL_FAILED")
            print(json.loads(result.content[0].text))
            print(await session.list_resources())
            print(await session.list_prompts())

if __name__ == "__main__":
    asyncio.run(main())
