import time
start = time.perf_counter()

def a(n):
    if n == 0:
        return 2
    if n == 1:
        return 1
    if n%3 == 2:
        return 2 * ((n+1)//3)
    else:
        return 1

def sumofdigs(n):
    total = 0
    while n != 0:
        dig = n%10
        total += dig
        n //= 10
    
    return total

c0 = a(0)
c1 = a(0)*a(1) + 1

for n in range(2, 100):
    c = a(n)*c1 + c0
    c0 = c1
    c1 = c
    
print(sumofdigs(c))

stop = time.perf_counter()
print('Elapsed time:', stop-start)