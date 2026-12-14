import json
from pathlib import Path
from time import perf_counter
from performance import percentile

values = json.loads((Path(__file__).resolve().parent.parent / "fixtures/latency-ms.json").read_text())
print(f"Synthetic p95: {percentile(values)} ms")
start = perf_counter()
result = sum(range(10000))
print(f"Local calculation: {result}; {(perf_counter()-start)*1000:.3f} ms")
