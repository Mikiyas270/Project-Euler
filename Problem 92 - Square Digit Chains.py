import time
start = time.perf_counter()

lim = 10000000
memory89 = {89}
memory1 = {1}
count = 0
sqdig = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
for n in range(1, lim):
    submemory = {n}
    num = n
    while True:
        if num in memory89:
            memory89.update(submemory)
            count += 1
            break
        if num in memory1:
            memory1.update(submemory)
            break
        total = 0
        while num > 0:
            total += sqdig[num%10]
            num //= 10
        
        num = total
        submemory.add(num)
        
print(count)

stop = time.perf_counter()

print('Elapsed time:', stop-start)
