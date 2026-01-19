import time
start = time.perf_counter()

def digcount(a):
    arra = [0]*10
    
    while a != 0:
        d = a%10
        arra[d] += 1
        a //= 10

    return arra
    

# Only possible for n >= 100
n = 100
while True:
    d1 = digcount(n)
    d2 = digcount(2*n)
    d3 = digcount(3*n)
    d4 = digcount(4*n)
    d5 = digcount(5*n)
    d6 = digcount(6*n)
    
    if d1 == d2 and d2 == d3 and d3 == d4 and d4 == d5 and d5 == d6:
        print(n)
        break
    
    n += 1
    
stop = time.perf_counter()

print('Elapsed time:', stop-start)
    
    
