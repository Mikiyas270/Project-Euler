import time
start = time.perf_counter()
def isperm(a, b):
    counta = [0]*10
    countb = [0]*10
    
    while a > 0:
        dig = a%10
        counta[dig] += 1
        a //= 10
    
    while b > 0:
        dig = b%10
        countb[dig] += 1
        b //= 10
    
    return counta == countb

lst = []
n = 1
while True:
    num = n**3
    count = 0
    perms = []
    for x in lst:
        if isperm(num, x):
            perms.append(x)
            count += 1
    lst.append(num)
    if count == 4:
        print(perms[0])
        break
    n += 1
stop = time.perf_counter()
print('Elapsed time:', stop-start)


    
    
