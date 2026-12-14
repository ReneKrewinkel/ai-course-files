import json
from pathlib import Path
permissions = json.loads((Path(__file__).resolve().parent.parent / "fixtures/permissions.json").read_text())


def has_permission(role, permission):
    return isinstance(role, str) and permission in permissions.get(role, [])


def allowed_class(role, access_class):
    return has_permission(role, "sources:read") and (
        access_class == "employees" or (role == "admin" and access_class == "admins"))
