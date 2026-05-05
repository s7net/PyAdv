def my_sort(x, callback):
    value = x.copy()

    for _ in range(len(value)):
        for i in range(len(value) - 1):
            if callback(value[i]) > callback(value[i + 1]):
                value[i], value[i + 1] = value[i + 1], value[i]

    return value


# -------------------------------
# Example 1 (commented in your code)

# test = [7, 3, 4, 1, 8, 7, 1, 12, 13, 5, 1, 12]
# out = my_sort(test, lambda x: x)
# print(out)


# -------------------------------
# Example 2 (your active example)

def get_item(item):
    return item['A']  # یا هر کلیدی که میخوای بر اساسش مرتب کنی


d = [
    {'A': 10, 'B': 11},
    {'A': 8,  'B': 12},
    {'A': 18, 'B': 7}
]

out = my_sort(d, get_item)
print(out)