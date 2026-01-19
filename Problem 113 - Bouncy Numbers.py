import time
start = time.perf_counter()

def check_increasing(n):
    prev_dig = 10
    while n > 0:
        dig = n%10
        if dig > prev_dig:
            return False
        n //= 10
        prev_dig = dig
    
    return True

def check_decreasing(n):
    prev_dig = 0
    while n > 0:
        dig = n%10
        if dig < prev_dig:
            return False
        n //= 10
        prev_dig = dig
    
    return True

bouncy = 0
n = 1
while True:
    if not check_increasing(n) and not check_decreasing(n):
        bouncy += 1
    
    if bouncy/n >= 0.99:
        print(n)
        break
    n += 1

stop = time.perf_counter()
print('Elapsed time:', stop-start)

    
    
