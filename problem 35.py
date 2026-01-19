from math import log10, ceil

lim = 1000000
def isprime(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n%2 == 0 or n%3 == 0:
        return False
    for i in range(5, int(n**0.5)+1, 6):
        if n%i==0 or n%(i+2)==0:
            return False
    return True

arr = [2, 3, 11]

for n in range(5, lim, 6):
    if n not in arr and isprime(n):
        leng = ceil(log10(n))
        subarr = [n]
        pos = True
        num = n
        for i in range(leng-1):
            num = (num%10)*10**(leng-1) + num//10
            if not isprime(num):
                pos = False
                break
            subarr.append(num)
        if pos: arr.extend(subarr)
    
    if n+2 not in arr and isprime(n+2):
        leng = ceil(log10(n+2))
        subarr = [n+2]
        pos = True
        num = n+2
        for i in range(leng-1):
            num = (num%10)*10**(leng-1) + num//10
            if not isprime(num):
                pos = False
                break
            subarr.append(num)
        if pos: arr.extend(subarr)
    

print(arr)

        
        
    