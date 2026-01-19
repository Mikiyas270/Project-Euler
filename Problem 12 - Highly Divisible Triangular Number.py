import time
start = time.perf_counter()

def nodiv(n):
    num = n
    count = 1
    while num%2 == 0:
        num //= 2
        c += 1
    count *= c
    i = 3
    ans = 1
    while i*i <= n:
        count = 0
        while num%i == 0:
            num //= i
            count += 1
        ans *= (count+1)
        i += 2
    
    return ans*(count2+1)


n = 1
numdiv = nodiv(1)
while True:
    if n%2 == 0:
        count = nodiv(n//2) * nodiv(n+1)
    else :
        count = nodiv((n+1)//2) * nodiv(n)
    
    if count > 500:
        print(n*(n+1)//2)
        break
    n += 1
stop = time.perf_counter()
print('Elapsed Time:', stop-start)
            