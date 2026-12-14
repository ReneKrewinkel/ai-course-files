import "dotenv/config";
import OpenAI from "openai";
import Ajv from "ajv";
import { readFileSync, writeFileSync } from "node:fs";
const read = p => readFileSync(new URL(p, import.meta.url), "utf8");
try {
    if (!process.env.OPENAI_API_KEY || !process.env.OPENAI_MODEL) throw Error("Missing configuration");
    const document = process.argv[2] ? readFileSync(process.argv[2], "utf8") : read("../../reference/HLD.md");
    const schema = JSON.parse(read("../review-schema.json"));
    const client = new OpenAI({ timeout: 60000, maxRetries: 0 });
    const response = await client.responses.create({
        model: process.env.OPENAI_MODEL,
        instructions: read("../review-instructions.md"),
        input: JSON.stringify({document}),
        text: {format: {type:"json_schema", name:"hld_review", strict:true, schema}}
    });
    if (response.status !== "completed" || !response.output_text) throw Error("Invalid response");
    const result = JSON.parse(response.output_text);
    if (!new Ajv().compile(schema)(result)) throw Error("Invalid review");
    writeFileSync("HLD-REVIEW.json", JSON.stringify(result, null, 2), {flag:"wx"});
    console.log("Review proposal saved. Human approval required.");
} catch { console.error("Review not saved. Check configuration, API, input and existing output file."); process.exitCode=1; }
