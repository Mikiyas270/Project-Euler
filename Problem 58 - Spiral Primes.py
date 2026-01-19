import time
start = time.perf_counter()
def isprime(n):
    if n < 2:
        return False
    elif n == 2 or n == 3:
        return True
    elif n%2 == 0 or n%3 == 0:
        return False
    for i in range(5, int(n**0.5)+1, 6):
        if n%i == 0 or n%(i+2) == 0:
            return False
        
    return True


countp = 0
countdiag = 0

n = 3
while True:
    d1 = n**2
    d2 = n**2 - (n-1)
    d3 = n**2 - 2*(n-1)
    d4 = n**2 - 3*(n-1)
    countdiag += 4
    
    if isprime(d2):
        countp += 1
    if isprime(d3):
        countp += 1
    if isprime(d4):
        countp += 1
    
    ratio = countp/countdiag
    if ratio <= 0.1:
        print(n)
        break
    
    n += 2

stop = time.perf_counter()

print('Elapsed time:', stop-start)


