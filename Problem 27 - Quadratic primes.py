def sieve(n):
    sieve = [True]*(n+1)
    sieve[0] = False
    sieve[1] = False
    for i in range(2, int(n**0.5)+1):
        if sieve[i]:
            for j in range(i*i, n+1, i):
                sieve[j] = False
    
    return sieve


primes = sieve(2001000)
maxcount = 0
for i in range(-1000, 1000): 
    for j in range(-1000, 1001):
        if primes[j]:   
            count = 0
            for n in range(j):
                num = n**2 + i*n + j
                if not primes[num]: break
                count += 1
            if count > maxcount:
                    maxcount = count
                    a = i
                    b = j

    
print(maxcount)
print(a*b)
print(a)
print(b)

            
        
