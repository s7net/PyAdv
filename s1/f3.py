from time import perf_counter

start = perf_counter()

total = 0
i = 0

while i < 50_000_000:
    total += i
    i += 1  # این خط توی عکس جا افتاده بود!

end = perf_counter()

print(f"{end - start:.4f}")