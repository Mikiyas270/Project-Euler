import time
start = time.perf_counter()

total = 0
for n in range(1, 1001):
    total += n**n

print(total%(10**10))

stop = time.perf_counter()

print('Elapsed time:', stop-start)