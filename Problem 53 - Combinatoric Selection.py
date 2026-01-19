import time
start = time.perf_counter()

def comb(n, r):
    if r > n//2:
        r = n-r
    
    prod = 1
    fact = 1
    for i in range(r):
        prod *= (n-i)
    
    for i in range(1, r+1):
        fact *= i
    
    return prod//fact


count = 0
for n in range(1, 101):
    for r in range(0, n//2+1):
        if comb(n,r) > 1000000:
            count += abs(n-2*r) + 1
            break

print(count)

stop = time.perf_counter()

print('Elapsed time:', stop-start)
        