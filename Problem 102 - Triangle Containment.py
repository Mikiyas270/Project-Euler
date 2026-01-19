import time
start = time.perf_counter()

def helper(p1: tuple, p2: tuple, p3: tuple):
    """
    Checks if the line formed by p1 and p2, which 'opens' in the direction of 
    p3 contains the origin.
    """
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    
    if x1 != x2:
        m = (y2- y1)/(x2 - x1)
        b = y1-m*x1
        
        if (y3 >= m * x3 + b and b <= 0) or (y3 < m * x3 + b and b > 0):
            return True
        else:
            return False
    else:
        x = x1
        
        if (x3 >= x and x <= 0) or (x3 < x and x > 0):
            return True
        else:
            return False
    
count = 0
with open('0102_triangles.txt') as file:
    for line in file:
        line = line.strip()
        coordinates = line.split(',')
        p1 = [int(x) for x in coordinates[0:2]]
        p2 = [int(x) for x in coordinates[2:4]]
        p3 = [int(x) for x in coordinates[4:6]]
        if helper(p1, p2, p3) and helper(p2, p3, p1) and helper(p3, p1, p2):
            count += 1


print(count)
stop = time.perf_counter()
print('Elapsed time:', stop-start)
            
            
    