import { isValidQuestion } from "./question-validator.js";
import { buildContext } from "./context-builder.js";
import { validateResponse } from "./response-validator.js";

// De twee services worden meegegeven, zodat offline tests mogelijk zijn.
export const answerQuestion = async (question, retrieve, generateAnswer) => {
    if (!isValidQuestion(question)) throw new Error("Ongeldige vraag");
    const sources = buildContext(await retrieve(question));
    if (!sources.length) {
        return { result: { status: "insufficient_context", answer: "Onvoldoende informatie.", sources: [] }, sources, tokens: null };
    }
    const { result, tokens } = await generateAnswer(question, sources);
    if (!validateResponse(result, sources)) throw new Error("Ongeldig antwoord");
    return { result, sources, tokens };
};
