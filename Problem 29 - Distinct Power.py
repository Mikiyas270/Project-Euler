import time
# brute force way (easy)
start = time.perf_counter()

lst = []
for a in range(2, 101):
    for b in range(2, 101):
        num = a**b
        if num not in lst:
            lst.append(num)

print(len(lst))

