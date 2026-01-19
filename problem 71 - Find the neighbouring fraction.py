import time
start = time.perf_counter()
from math import ceil
lim = 1000000
closer = 0
closerFraction = 0
for n in range(1, lim):
    if n%3 == 0:
        continue
    num = n
    denom = ceil(7*(n/3))
    
    if denom <= lim:
        fraction = num/denom
        if fraction > closer:
            closer = fraction
            closerFraction = (num, denom)


print(closer)
print(closerFraction)
stop = time.perf_counter()

print('Elapsed time:', stop-start)

