// Module 06: echte MCP-client, met stdio-transport uit module 05.
import {Client} from '@modelcontextprotocol/sdk/client/index.js';
import {StdioClientTransport} from '@modelcontextprotocol/sdk/client/stdio.js';
import {fileURLToPath} from 'node:url';
import {dispatch} from './core.js';

const input=JSON.parse(process.argv[2]);
// Zelfde contracten en allowlist als de read-only server; geen willekeurige tools.
await dispatch(input.name,input.arguments);
const client=new Client({name:'n8n-lab-bridge',version:'0.6.0'});
try {
    await client.connect(new StdioClientTransport({command:process.execPath,args:[fileURLToPath(new URL('./server.js',import.meta.url))],env:{PATH:process.env.PATH??'',KA_MODE:'fixture'}}));
    const listed=await client.listTools();
    if(!listed.tools.some(t=>t.name===input.name))throw new Error('TOOL_NOT_AVAILABLE');
    const result=await client.callTool({name:input.name,arguments:input.arguments});
    if(result.isError||result.content?.length!==1||result.content[0].type!=='text')throw new Error('TOOL_FAILED');
    console.log(JSON.stringify({result:JSON.parse(result.content[0].text),mode:'live-mcp-stdio-fixture'}));
} finally { await client.close(); }
