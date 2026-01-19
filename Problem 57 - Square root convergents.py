import time
start = time.perf_counter()

from math import floor, log10
def leng(n):
    return floor(log10(n)) + 1

x = 1
y = 1
count = 0
for i in range(1, 1000):
    x, y = x+2*y, x+y
    
    if leng(x) > leng(y):
        count += 1
        
print(count)

stop = time.perf_counter()

print('Elapsed time:', stop-start)
    