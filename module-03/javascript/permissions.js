const permissions = {"employee": ["questions:create", "sources:read"], "admin": ["questions:create", "sources:read", "documents:create", "documents:update", "documents:delete", "indexing:manage", "system:read"]};
export const hasPermission = (role,permission) => Object.hasOwn(permissions,role) && permissions[role].includes(permission);
console.log(hasPermission("employee","documents:delete"),hasPermission("admin","documents:delete"));
