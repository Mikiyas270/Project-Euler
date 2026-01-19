import time
start = time.perf_counter()
def reverse(n):
    ans = 0
    while n != 0:
        d = n%10
        ans = ans*10 + d
        n //= 10
    
    return ans

count = 0
for n in range(1, 10000):
    num = n
    lychrel = True
    for i in range(50):
        num = num + reverse(num)
        if num == reverse(num):
            lychrel = False
            break
    
    if lychrel:
        count += 1

print(count)
stop = time.perf_counter()

print('Elapsed time:', stop-start)

        
        


        