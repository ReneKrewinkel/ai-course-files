import { readFileSync } from "node:fs";
const transitions = JSON.parse(readFileSync(new URL("../fixtures/transitions.json", import.meta.url), "utf8"));
export const canTransition = (current, next) =>
    typeof current === "string" && Object.hasOwn(transitions, current) &&
    transitions[current].includes(next);
