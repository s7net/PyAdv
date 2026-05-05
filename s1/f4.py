from time import perf_counter
from sys import getsizeof


# Generator (Stream Processing)
def func1(n):
    i = 0
    while i < n:
        yield i
        i += 1


start = perf_counter()

total = 0
out = func1(50_000_000)

for item in out:
    total += item

end = perf_counter()

print(f"{end - start:.4f}")
print(getsizeof(out))