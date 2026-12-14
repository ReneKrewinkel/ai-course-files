import { cosineSimilarity } from "./similarity.js";
for (const [a, b] of [
    [[3, 4], [6, 8]],
    [[1, 0], [0, 1]],
    [[1, 0], [-1, 0]]
]) {
    console.log(cosineSimilarity(a, b));
}
