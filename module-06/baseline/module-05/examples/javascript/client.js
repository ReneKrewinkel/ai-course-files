import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { fileURLToPath } from "node:url";
const client = new Client({name:"course-client",version:"1.0.0"});
try {
    await client.connect(new StdioClientTransport({command:process.execPath,args:[fileURLToPath(new URL("./server.js",import.meta.url))]}));
    console.log((await client.listTools()).tools.map(t=>t.name));
    const result = await client.callTool({name:"get_document",arguments:{documentId:"02"}});
    if (result.isError) throw new Error("TOOL_FAILED");
    console.log(JSON.parse(result.content[0].text));
    console.log(await client.listResources());
    console.log(await client.listPrompts());
} finally { await client.close(); }
