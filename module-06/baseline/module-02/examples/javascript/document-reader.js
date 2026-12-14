import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

export const readDocuments = (directory) => {
    const files = readdirSync(directory, { withFileTypes: true })
        .filter(file => file.isFile() && file.name.endsWith(".md"))
        .sort((a, b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0);
    return files.map(file => {
        const path = join(directory, file.name);
        if (statSync(path).size > 100000) throw new Error("Oefenbestand te groot");
        return { source: file.name, text: readFileSync(path, "utf8") };
    });
};
