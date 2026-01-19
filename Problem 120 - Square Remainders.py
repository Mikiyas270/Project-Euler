import time
start = time.perf_counter()

# By doing some modulo arithmetic, we find that
# (a-1)^n + (a+1)^n = 2 (mod a^2) if n is even and
# (a-1)^n + (a+1)^n = 2an (mod a^2) if n is odd
# So to maximize r, we must make 2an as close as possible
# to a^2 from below, but not equal.

# Method 1
from math import ceil

def rmax(a):
    return 2*a*(ceil(a/2)-1)

total = 0
for a in range(3, 1001):
    total += rmax(a)

print(total)

# Method 2

# By considering the parity of the summands, we can further
# simplify the sum, by using the properties of the sum of the
# first n integers and corresponding square sums.

sum_rmax = 4 * (1 + 500**2 + 2 * (500*499*(2*499+1)/6 - 1)) - 4*500 + 2 - 2*(499*500/2 - 1)
print(sum_rmax)

stop = time.perf_counter()
print('Elapsed time:', stop-start)


    