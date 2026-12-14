"""Module 06: echte MCP-client voor de stdio-server uit module 05."""
import asyncio
import json
import os
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from core import dispatch

async def main():
    data=json.loads(sys.argv[1])
    dispatch(data['name'],data['arguments'])
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name('server.py'))],env={'PATH':os.environ.get('PATH',''),'KA_MODE':'fixture'})
    async with stdio_client(params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            if data['name'] not in {t.name for t in (await session.list_tools()).tools}:
                raise ValueError('TOOL_NOT_AVAILABLE')
            result=await session.call_tool(data['name'],arguments=data['arguments'])
            if result.isError or len(result.content)!=1 or result.content[0].type!='text':
                raise ValueError('TOOL_FAILED')
            print(json.dumps({'result':json.loads(result.content[0].text),'mode':'live-mcp-stdio-fixture'},ensure_ascii=False))

if __name__=='__main__':
    asyncio.run(main())
