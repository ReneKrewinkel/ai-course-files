import json
import math
import re
from pathlib import Path
BASE = Path(__file__).resolve().parent
DOCUMENTS = json.loads((BASE / "../fixtures/documents.json").read_text(encoding="utf-8"))
TOOLS = json.loads((BASE / "../../reference/contracts/tools.json").read_text(encoding="utf-8"))


def fail():
    raise ValueError("INVALID_ARGUMENTS")


def known(value):
    return isinstance(value, str) and any(d["id"] == value for d in DOCUMENTS)


def get(value):
    if not known(value):
        fail()
    return next(d for d in DOCUMENTS if d["id"] == value)


def words(text):
    return set(re.findall(r"[^\W_]+", text.lower(), re.UNICODE))


def text_ok(value, maximum):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= maximum


def list_ok(value):
    return isinstance(value, list) and len(value) <= 6 and all(known(x) for x in value) and len(set(value)) == len(value)


def fixture_search(query, limit):
    terms = words(query)
    hits = [{"documentId": d["id"], "source": d["source"], "text": d["text"], "score": len(terms & words(d["text"]))} for d in DOCUMENTS]
    return sorted((h for h in hits if h["score"] > 0), key=lambda h: (-h["score"], h["documentId"]))[:limit]


def dispatch(name, args, search=fixture_search):
    tool = next((t for t in TOOLS if t["name"] == name), None)
    if tool is None or not isinstance(args, dict):
        fail()
    schema = tool["inputSchema"]
    if set(args) - set(schema["properties"]) or set(schema["required"]) - set(args):
        fail()
    if name == "search_knowledge":
        limit = args.get("limit", 3)
        if not text_ok(args["query"], 1000) or type(limit) is not int or not 1 <= limit <= 6:
            fail()
        hits = search(args["query"], limit)
        if not isinstance(hits, list) or len(hits) > limit:
            raise ValueError("INVALID_SEARCH_RESULT")
        for h in hits:
            if not isinstance(h, dict) or not known(h.get("documentId")) or h.get("source") != get(h["documentId"])["source"] or not text_ok(h.get("text"), 3000) or h["text"] not in get(h["documentId"])["text"] or type(h.get("score")) not in (int, float) or not math.isfinite(h["score"]):
                raise ValueError("INVALID_SEARCH_RESULT")
        return {"hits": [{k:h[k] for k in ("documentId","source","text","score")} for h in hits], "mode": "fixture" if search is fixture_search else "rag-demo"}
    if name == "get_document":
        d = get(args["documentId"])
        return {"documentId":d["id"], "source":d["source"], "text":d["text"]}
    if name == "get_document_sources":
        d = get(args["documentId"])
        return {"documentId":d["id"], "sources":[d["source"]]}
    if name == "get_index_status":
        return {"documentId":args["documentId"], "status":get(args["documentId"])["status"], "mode":"fixture"}
    if name == "validate_response":
        if not text_ok(args["answer"], 3000) or not list_ok(args["sources"]) or not list_ok(args["allowedSources"]):
            fail()
        return {"valid":bool(args["sources"]) and all(s in args["allowedSources"] for s in args["sources"]), "scope":"source-membership-only"}
    if name == "get_collection_info":
        return {"name":"novatech-fixture", "documents":len(DOCUMENTS), "mode":"fixture"}
    fail()
