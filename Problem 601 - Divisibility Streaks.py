import time
start = time.perf_counter()

# Using the fact streak(n) = k iff that n = 1 (mod i) for 1 <= i <= n and
# n != 1 (mod i + 1), and using some chinese remainder algorithm, and iterative
# perspective.

from math import ceil, floor

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

total = 1
a = 1
for i in range(2, 32):
    a *= i/gcd(i, a)
    d = gcd(a, i+1)
    amount = ceil((4**i - 1)/a) - 1
    total += amount - floor(amount*d/(i+1))

print(total)

stop = time.perf_counter()
print('Elapsed time:', stop-start)



    
    
    