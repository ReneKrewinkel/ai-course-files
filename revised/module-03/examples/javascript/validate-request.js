import Ajv from "ajv";
import { readFileSync } from "node:fs";
import { validQuestion } from "./request-rules.js";
const schema = JSON.parse(readFileSync(new URL("../../reference/contracts/question-request.schema.json", import.meta.url), "utf8"));
const validate = new Ajv().compile(schema);
for (const data of [{question:"Wat is een API?"},{question:42},{question:"   "},{message:"AI?"},{question:"AI?",role:"admin"}]) {
    console.log(JSON.stringify(data), Boolean(validate(data) && validQuestion(data)));
}
