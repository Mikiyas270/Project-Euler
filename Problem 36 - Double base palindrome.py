import time
start = time.perf_counter()

from math import log10, floor
def tobinary(n):
    num = n
    ans = 0
    i = 0
    while num > 0:
        r = num%2
        ans += r *10**i
        num //= 2
        i += 1
    
    return ans

def reverse(n):
    ans = 0
    while n > 0:
        ans = ans*10 + n%10
        n //= 10
    return ans

total = 0
lim = 1000000
for n in range(0, lim):
    if n == reverse(n):
        binary = tobinary(n)
        if binary == reverse(binary):
            total += n
        


print(total)

stop = time.perf_counter()
print(stop-start)
