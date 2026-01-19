import time
start = time.perf_counter()
def sieve(limit):
    sieve = [True]*(limit+1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit**0.5)+1):
        if sieve[i]:
            for j in range(i*i, limit+1, i):
                sieve[j] = False
    
    return sieve

primes = sieve(10000)

def check(a, b):
    if a == b:
        return True  # Same numbers
    count_a = [0] * 10
    count_b = [0] * 10
    
    while a > 0:
        count_a[a % 10] += 1
        a //= 10
    while b > 0:
        count_b[b % 10] += 1
        b //= 10
    
    return count_a == count_b

n = 1000
while n < 10000:
    if primes[n]:
        d = 1
        while n+2*d < 10000:
            if primes[n+d] and primes[n+2*d]:
                if check(n, n+d) and check(n, n+2*d):
                    print(n, d)
                    break
            d += 1
    n += 1
    
stop = time.perf_counter()

print('Elapsed time:', stop-start)