from time import perf_counter


# Generator 1
def func1(n):
    i = 0
    while i < n:
        yield i
        i += 1


# Generator 2 (uses func1)
def func2(n):
    for item in func1(n):
        yield item ** 2


# -------------------------------

start = perf_counter()

total = 0
out = func2(10)

for item in out:
    total += item

end = perf_counter()

print(f"{end - start:.4f}")