import time
start = time.perf_counter()

def sieve(limit):
    sieve = [True]*(limit+1)
    sieve[0] = sieve[1] = False
    for i in range(2, limit+1):
        for j in range(i*i, limit+1, i):
            sieve[j] = False
    
    return sieve

def checkpan(n):
    poss = [1, 2, 3, 4, 5, 6, 7]
    digits = []
    while n != 0:
        r = n%10
        if r not in poss or r in digits:
            return False
        digits.append(r)
        n //= 10
    return True

primes = sieve(7654321)
for n in range(7654321, 1000000, -1):
    if primes[n]:
        if checkpan(n):
            print(n)
            break

end = time.perf_counter()

print('Time elapsed:', end-start)



