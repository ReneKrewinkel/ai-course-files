import dotenv from "dotenv";
import { fileURLToPath } from "node:url";

dotenv.config({ path: fileURLToPath(new URL("./.env", import.meta.url)), quiet: true });

export const required = (name) => {
    const value = process.env[name]?.trim();
    if (!value) throw new Error(`Missing configuration: ${name}`);
    return value;
};

export const dimensions = () => {
    const raw = required("EMBEDDING_DIMENSIONS");
    const size = Number(raw);
    if (!/^\d+$/.test(raw) || !Number.isSafeInteger(size) || size < 1) {
        throw new Error("Invalid embedding dimensions");
    }
    return size;
};
