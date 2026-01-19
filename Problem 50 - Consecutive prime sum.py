
def sieve(limit):
    sieve = [True]*(limit+1)
    sieve[0] = False
    sieve[1] = False
    for i in range(2, limit+1):
        if sieve[i]:
            for j in range(i*i, limit+1, i):
                sieve[j] = False
    
    return sieve

lim = 1000000
sieve = sieve(lim)

i = 2
maxcount = 1
maxtotal = 2

while i<lim:
    if sieve[i]:
        total = i
        j = i + 1
        count = 1
        while j < lim:
            if sieve[j]:
                count += 1
                total += j
                if total >= lim: break

                if count > maxcount and sieve[total]:
                    maxcount = count
                    maxtotal = total
            j += 1
    i += 1
    
print(maxtotal)
print(maxcount)
        
  
        
        
        