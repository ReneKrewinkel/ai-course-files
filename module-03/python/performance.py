import time
start = time.perf_counter()
total = sum(range(100000))
print("Resultaat:", total, "Duur:", (time.perf_counter()-start)*1000, "ms")
