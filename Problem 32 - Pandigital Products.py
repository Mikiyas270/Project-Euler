import time
start = time.perf_counter()
# Only 4 digit products are possible
ans = 0
anslst = []
a = 1
while a < 10:
    b = 1000
    while b < 10000:
        prod = a*b
        arr = [a]
        if prod >= 10000: 
            break
        duplicate = False
        num = b
        while num != 0:
            dig = num%10
            if dig in arr or dig==0:
                duplicate = True
                break
            arr.append(dig)
            num //= 10
        if duplicate: 
            b += 1
            continue
        duplicate = False
        num = prod
        while num != 0:
            dig = num%10
            if dig in arr or dig==0:
                duplicate = True
                break
            arr.append(dig)
            num //= 10
        if duplicate: 
            b += 1
            continue
        if prod not in anslst:
            ans += prod
            anslst.append(prod)
        b += 1
    a += 1

a = 10
while a < 100:
    b = 100
    num = a
    arr = []
    duplicate = False
    while num != 0:
        dig = num%10
        if dig in arr or dig == 0:
            duplicate = True
            break
        arr.append(dig)
        num //= 10
    if duplicate:
        a += 1
        continue
    while b < 1000:
        arr2 = arr.copy()
        prod = a*b
        if prod >= 10000:
            break
        if prod < 1000:
            b += 1
            continue
        duplicate = False
        num = b
        while num != 0:
            dig = num%10
            if dig in arr2 or dig==0:
                duplicate = True
                break
            arr2.append(dig)
            num //= 10
        if duplicate: 
            b += 1
            continue
        duplicate = False
        num = prod
        while num != 0:
            dig = num%10
            if dig in arr2 or dig==0:
                duplicate = True
                break
            arr2.append(dig)
            num //= 10
        if duplicate: 
            b += 1
            continue
        if prod not in anslst: 
            ans += prod
            anslst.append(prod)
        b += 1
    a += 1
    

print(ans)
print(anslst)

stop = time.perf_counter()

print(stop-start)




        
        
        
        
        
        