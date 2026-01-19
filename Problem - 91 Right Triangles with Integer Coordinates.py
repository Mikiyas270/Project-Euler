import time
start = time.perf_counter()
lim = 500
count = 0
def checkright(x1, y1, x2, y2):
    res1 = x1*x2 + y1*y2
    res2 = x2*(x2-x1) + y2*(y2-y1)
    res3 = x1*(x2-x1) + y1*(y2-y1)
    return res1 == 0 or res2 == 0 or res3 == 0


for y1 in range(0, lim+1):
    for x1 in range(0, lim+1):
        if x1 != 0 or y1 != 0:
            for x2 in range(x1+1, lim+1):
                q = (x2, y1)
                if x1 == 0:
                    count += 1
            for y2 in range(y1+1, lim+1):
                for x2 in range(0, x1+1):
                    if checkright(x1, y1, x2, y2):
                        count += 1

print(count)

stop = time.perf_counter()
print('Elapsed time:', stop-start)