import time
start = time.perf_counter()
from math import floor, log10
def dig(n,r):
    leng = floor(log10(n)) + 1
    return n%(10**(leng-r))//(10**(leng-r-1))
        
def d(n):
    k = 2
    while True:
        if n < 1+((9*k-10)*10**(k-1)+1)//9:
            lowboun = 1+((9*(k-1)-10)*10**(k-2)+1)//9
            num = 10**(k-2) + (n-lowboun)//(k-1)
            r = (n-lowboun)%(k-1)
            return dig(num, r)
        k += 1
            
prod = 1         
for i in range(0, 7):
    prod *= d(10**i)

print(prod)

stop = time.perf_counter()

print('TIme elapsed:', stop-start)