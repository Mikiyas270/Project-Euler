lim = 1000000  # Due to the nature of growth of a number compared to its sum of digits of fifth power
               # the possible numbers have an upper bound

sumtotal = 0
for n in range(10, lim): 
    num = n
    total = 0
    while num != 0:
        dig = num%10   # Extract the last units place digit
        total += dig**5   
        num //= 10    # Shift the digits to the right
    
    if total == n:
        sumtotal += total
        print(n)

print(sumtotal)
        

    
        
    