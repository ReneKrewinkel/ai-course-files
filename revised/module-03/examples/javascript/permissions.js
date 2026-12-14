import { readFileSync } from "node:fs";
const permissions = JSON.parse(readFileSync(new URL("../fixtures/permissions.json", import.meta.url), "utf8"));
export const hasPermission = (role, permission) =>
    typeof role === "string" && Object.hasOwn(permissions, role) &&
    permissions[role].includes(permission);
export const allowedClass = (role, accessClass) =>
    hasPermission(role, "sources:read") &&
    (accessClass === "employees" || (role === "admin" && accessClass === "admins"));
