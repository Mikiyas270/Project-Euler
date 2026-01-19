import time
start = time.perf_counter()

lim = 1000000
p = {}

for i in range(50):
    p[i] = 1
p[50] = 2
n = 51
second_sum = 0
while p[n-1] <= lim:
    second_sum += p[n-51]
    p[n] = p[n-1] + 1 + second_sum
    n += 1

print(n-1)
print(p[n-1])

stop = time.perf_counter()
print('Elapsed time:', stop-start)
