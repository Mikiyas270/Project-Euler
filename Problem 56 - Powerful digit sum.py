import time
start = time.perf_counter()
def digsum(n):
    total = 0
    while n!=0:
        d = n%10
        total += d
        n //= 10
    
    return total

maxdigsum = float('-inf')
for a in range(1, 100):
    for b in range(1, 100):
        num = a ** b
        digitsum = digsum(num)
        if digitsum > maxdigsum:
            maxdigsum = digitsum
            
    

print(maxdigsum)
stop = time.perf_counter()

print("Elapsed time:", stop-start)
        