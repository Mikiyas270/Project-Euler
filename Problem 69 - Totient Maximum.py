import time
start = time.perf_counter()
def sieve(lim):
    sieves = [True] * (lim+1)
    sieves[0] = sieves[1] = False
    
    for i in range(2, int(lim**0.5) + 1):
        if sieves[i]:
            for j in range(i*i, lim+1, i):
                sieves[j] = False
    
    return sieves


limit = 1000000
primes = sieve(limit)
prod = 1
prodphi = 1

i = 2
while True:
    if primes[i]:
        if i * prod >= limit:
            break
        prod *= i
    
    i += 1

print(prod)
stop = time.perf_counter()

print(stop-start)
