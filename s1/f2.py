from time import perf_counter


def func1(n):
    i = 0
    while i < n:
        i += 1


# -------------------------------
# Measuring execution time

start = perf_counter()

func1(5_000_000_000)

end = perf_counter()

print(end - start)