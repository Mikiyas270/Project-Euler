import time
start = time.perf_counter()

lim = 1000
primes = [2]
d = [(0, 0), (1, 1), (2, 3)] # keeps track of d(n) and d(n^2), the number of divisors of n and n^2
n = 3
while d[-1][1]//2 + 1 <= lim:
    i = 0
    sqrt = n**0.5
    while primes[i] <= sqrt:
        if n%primes[i] == 0:
            num = n
            power = 0
            while num%primes[i] == 0:
                num //= primes[i]
                power += 1
            
            a = n//(primes[i]**power)
            no_of_divisors_n = (power + 1) * d[a][0]
            no_of_divisors_n2 = (2*power + 1) * d[a][1]
            d.append((no_of_divisors_n, no_of_divisors_n2))
            break
        i += 1
    else:
        d.append((2, 3))
        primes.append(n)
    n += 1

print(n-1)

stop = time.perf_counter()
print('Elapsed time: ', stop-start)


                
    

