import { readFileSync } from "node:fs";
const __read = path => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
export const loadPlan = () => ({
    issues: __read("../../reference/backlog.json"),
    functions: __read("../../reference/functions.json"),
    stories: __read("../../reference/stories.json"),
    entities: __read("../../reference/entities.json"),
    requirements: __read("../../baseline/reference/requirements.json"),
    tests: __read("../../baseline/reference/test-cases.json"),
    components: __read("../../reference/components.json")
});
