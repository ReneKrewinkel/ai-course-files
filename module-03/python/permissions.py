permissions = {'employee': ['questions:create', 'sources:read'], 'admin': ['questions:create', 'sources:read', 'documents:create', 'documents:update', 'documents:delete', 'indexing:manage', 'system:read']}

def has_permission(role,permission):
    return permission in permissions.get(role,[])

if __name__ == "__main__":
    print(has_permission("employee","documents:delete"),has_permission("admin","documents:delete"))
