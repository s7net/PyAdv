import random
from functools import partial


def print_array(data):
    for item in data:
        print(item, end=' ')
    print()


def generate_randoms(n):
    for _ in range(n):
        yield random.randint(1, 100)


def is_greater_than(x, threshold):
    return x > threshold


# -------------------------------

data = generate_randoms(20)

print("All numbers:")
print_array(data)

# چون generator یکبار مصرفه، دوباره بساز
data = generate_randoms(20)

filtered_data = filter(
    partial(is_greater_than, threshold=50),
    data
)

print("Filtered (>50):")
print_array(filtered_data)