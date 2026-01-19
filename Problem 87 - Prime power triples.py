import time
start = time.perf_counter()

def sieve(lim):
    primes = [True]*(lim+1)
    primes[0] = primes[1] = False
    
    for i in range(2, int(lim**0.5)+1):
        if primes[i]:
            for j in range(i*i, lim+1, i):
                primes[j] = False
    
    return primes

lim = 50000000
count = 0
nums = set()
primes = sieve(int(lim**(1/2)) + 1)
upper1 = int(lim**(1/4))
for k in range(upper1+1):
    if primes[k]:
        upper2 = int((lim-k**4)**(1/3))
        for j in range(upper2+1):
            if primes[j]:
                upper3 = int((lim-k**4-j**3)**(1/2))
                for i in range(upper3+1):
                    if primes[i]:
                        num = i**2 + j**3 + k**4
                        if num < lim:
                            if num not in nums:
                                nums.add(num)
                                count += 1

print(count)

stop = time.perf_counter()
print('Elapsed Time:', stop-start)