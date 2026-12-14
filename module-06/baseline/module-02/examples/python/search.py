import sys
from retrieval_service import retrieve

try:
    results = retrieve(" ".join(sys.argv[1:]))
    for r in results:
        print(r["source"], "chunk", r["chunk"], "score", f"{r['score']:.4f}")
        print(r["text"], "\n")
    print("Resultaten:", len(results))
except Exception:
    print("Zoeken mislukt.", file=sys.stderr)
    sys.exit(1)
