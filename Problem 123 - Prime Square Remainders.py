import time
start = time.perf_counter()

def prime(n):
    if n == 0 or n == 1:
        return False
    if n == 2 or n == 3:
        return True
    
    if n%2 == 0 or n%3 == 0:
        return False
    
    for j in range(5, int(n**0.5)+1, 6):
        if n%j == 0 or n%(j+2) == 0:
            return False
    
    return True

lim = 10**10
count = 0
i = 1
while True:
    if prime(i):
        count += 1
        if 2*count*i >= lim:
            print(count)
            break
    
    i += 1

stop = time.perf_counter()
print('Elapsed time:', stop-start)


            
        