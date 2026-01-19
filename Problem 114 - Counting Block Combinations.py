import time
start = time.perf_counter()

p = [0]*51
p[0] = p[1] = p[2] = 1
p[3] = 2
second_sum = 0
for n in range(4, 51):
    second_sum += p[n-4]
    p[n] = p[n-1] + 1 + second_sum

print(p[50])

stop = time.perf_counter()
print('Elapsed time:', stop-start)
    
