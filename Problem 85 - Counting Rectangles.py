import time
start = time.perf_counter()

lim = 2000000
minimum = 2000000
for m in range(1, 2000):
    for n in range(1, 2000):
        num = n*(n+1)/2 * m*(m+1)/2
        dist = abs(num-lim)
        if dist < minimum:
            minimum = dist
            area = n*m

print(minimum)
print(area)

stop = time.perf_counter()
print('Elapsed:', stop-start)