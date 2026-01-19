# 22 is key
from math import log10, floor
count = 0

for power in range(1, 22):
    for n in range(1, 10):
        if floor(log10(n**power)) + 1 == power:
            count += 1
    
print(count)



