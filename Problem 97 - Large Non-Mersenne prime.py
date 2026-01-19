import time
start = time.perf_counter()

num = 28433*2**7830457 + 1
print(num%(10**10))

stop = time.perf_counter()

print('Elapsed time:', stop-start)