from permissions import allowed_class


def select_scope(documents, verified_role):
    return [dict(documentId=d["id"], version=d["activeVersion"],
                 generationId=d["activeGenerationId"])
            for d in documents if d.get("deleted") is False
            and d.get("externalApproved") is True
            and allowed_class(verified_role, d.get("accessClass"))
            and isinstance(d.get("activeGenerationId"), str)
            and d["activeGenerationId"]
            and type(d.get("activeVersion")) is int and d["activeVersion"] > 0]


def allowed_hit(hit, scope):
    return any(s["documentId"] == hit.get("documentId")
               and s["version"] == hit.get("version")
               and s["generationId"] == hit.get("generationId") for s in scope)
