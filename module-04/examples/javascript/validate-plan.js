import { loadPlan } from "./load-plan.js";
import { validatePlan } from "./plan-validator.js";
try {
    const plan = loadPlan();
    const findings = validatePlan(plan);
    if (findings.length) {
        findings.forEach(f => console.error(f));
        process.exitCode = 1;
    } else {
        console.log(`PLAN STRUCTURE OK: ${plan.requirements.length} requirements, ${plan.issues.length} issues, ${plan.functions.length} functions`);
        console.log("Coverage is planned; no product test or human approval is implied.");
    }
} catch (error) {
    console.error("Plan could not be loaded:",error.message);
    process.exitCode = 1;
}
