import time
start = time.perf_counter()

def tiles(m: int, n:int):
    """
    m: color block width
    n: total tile width
    """
    
    p = [0]*(n+1)
    for i in range(m):
        p[i] = 1
    
    for k in range(m, n+1):
        p[k] = p[k-1] + p[k-m]
    
    return p[n] - 1

print(tiles(2, 50) + tiles(3, 50) + tiles(4, 50))

stop = time.perf_counter()
print('Elapsed time:', stop-start)
