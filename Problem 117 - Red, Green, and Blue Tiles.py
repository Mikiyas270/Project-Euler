import time
start = time.perf_counter()

p = {}
lim = 50
p[0] = p[1] = 1
p[2] = 2
p[3] = 4

for k in range(4, lim+1):
    p[k] = p[k-1] + p[k-2] + p[k-3] + p[k-4]

print(p[lim])

stop = time.perf_counter()
print('Elapsed Time:', stop-start)

    
    
