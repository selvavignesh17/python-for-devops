arr = [1, 4, 4, 4, 5, 3]
n = len(arr)
types = {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
max_count = 0

for i in range(n):
    if str(arr[i]) in types:
        types[str(arr[i])] = types[str(arr[i])] + 1

for value in types.values():
    if value > max_count:
        max_count = value

for key, value in types.items():
    if value == max_count:
        print(int(key))
        break
    