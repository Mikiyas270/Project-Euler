import time
start = time.perf_counter()
def isprime(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n%2 == 0 or n%3 == 0:
        return False
    for i in range(5, int(n**0.5)+1, 6):
        if n%i==0 or n%(i+2)==0:
            return False
    
    return True

n = 5
while True:
    if not isprime(n):  
        k = 1
        num = n - 2
        while num > 0:
            found = False
            if isprime(num):
                found = True
                break
            k += 1
            num = n - 2*k**2
        
        if not found:
            print(n)
            break
    n += 2

stop = time.perf_counter()

print('Elapsed time:', stop-start)