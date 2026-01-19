import time
start = time.perf_counter()
x = []
lim = 11
for i in range(lim+1):
    x.append(i)

for j in range(2, lim+1):
    if x[j] == j:
        for k in range(j, lim+1 ,j):
            x[k] = int(x[k]*(1-1/j))
            
print(sum(x)-1)
stop = time.perf_counter()

print('Elapsed time:', stop-start)