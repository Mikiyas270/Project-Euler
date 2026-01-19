import time
start = time.perf_counter()
from math import floor, ceil

def period(N):
    """
    Determines the period of the continued fraction of square root of N, where N is irrational
    """
    sqrt = N**0.5
    a = (floor(sqrt), 1, floor(sqrt))
    refnum0 = ceil(a[1]/(sqrt-a[2])-1)
    refnum1 = (N - a[2]**2)//a[1]
    refnum2 = refnum0 * refnum1 - a[2]
    a = (refnum0, refnum1, refnum2)
    count = 0
    while True:
        num0 = ceil(a[1]/(sqrt-a[2]) - 1)
        num1 = (N - a[2]**2)//a[1]
        num2 = num0*num1 - a[2]
        count += 1
        a = (num0, num1, num2)
        if num0 == refnum0 and num1 == refnum1 and num2 == refnum2:
            return count


lim = 10000
count = 0
for n in range(2, lim+1):
    if int(n**0.5) != n**0.5:
        if period(n)%2 == 1:
            count += 1

print(count)
stop = time.perf_counter()
print('Elapsed time:', stop-start)