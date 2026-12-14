import { loadPlan } from "./load-plan.js";
import { topologicalWaves, readyCandidates } from "./planning.js";
import { validatePlan } from "./plan-validator.js";
const plan = loadPlan();
const findings = validatePlan(plan);
if (findings.length) {
    console.error(findings.join("\n"));
    process.exitCode = 1;
} else {
    for (const [index,wave] of topologicalWaves(plan.issues).entries()) console.log(`Wave ${index+1}: ${wave.join(", ")}`);
    console.log("Ready in original proposal:", JSON.stringify(readyCandidates(plan.issues)));
    console.log("Simulation if ISS-001 is authorized to review:", JSON.stringify(readyCandidates(plan.issues,["ISS-001"])));
}
