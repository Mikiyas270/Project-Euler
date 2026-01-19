import time
start = time.perf_counter()

facts = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]


def digfact(n):
    total = 0
    while n != 0:
        total += facts[n%10]
        n //= 10
    
    return total

lim = 1000000
countTotal = 0
memory = {1:1, 2:1, 145:1, 40585:1, 169:3, 363601:3, 1454:3, 871:2, 872:2, 45361:2, 45462:2}
for n in range(1, lim):
    num = n
    count = 0
    submemory = []
    while True:
        if num in memory:
            count += memory[num]
            break
        submemory.append(num)
        num = digfact(num)
        count += 1
    for i in range(len(submemory)):
        memory[submemory[i]] = count - i
    if count == 60:
        countTotal += 1

print(countTotal)

stop = time.perf_counter()
print('Time elapsed', stop-start)