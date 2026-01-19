def count(n):
    count = 0
    if n%2 == 0:
        while n%2==0:
            n = n//2
        count = 1
    factor = 3
    while n>1 and count < 4:
        if n%factor == 0:
            while n%factor == 0:
                n = n//factor
            
            count += 1
        factor += 2
    
        
    
    return count

c1 = count(1); c2 = count(2); c3 = count(3); n = 4
while True:
    c4 = count(n)
    if c1 == 4 and c2 == 4 and c3 == 4 and c4 == 4:
        print(n-3)
        break
    c1 = c2
    c2 = c3
    c3 = c4
    n += 1

    
        
    
    