def sieve(n):
    primes = [True] * (n+1)
    primes[0] = primes[1] = False
    for i in range(2, int(n**0.5)+1):
        if primes[i]:
            for j in range(i*i, n+1, i):
                primes[j] = False
    
    return primes


lim = 10000
primes = sieve(lim-1)
d = {0: 0, 1: 0}  # Keeps track of d(n)
total = 0

for n in range(lim):
    if primes[n]:
        d[n] = 1
    else:
        for i in range(int(n**0.5)+1):
            if primes[i] and n%i == 0:
                num = n
                power = 0
                while num%i == 0:
                    num //= i
                    power += 1
                
                d[n] = (i ** (power+1) - 1)//(i-1) * (d[num]+num) - n
                if d[n] != n and d[n] in d and d[d[n]] == n:
                    total += n + d[n]
                    print(n, d[n])
                break

print(total)
                
                
                

            
                
    
