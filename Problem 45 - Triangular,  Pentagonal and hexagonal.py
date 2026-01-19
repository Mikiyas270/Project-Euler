import time
start = time.perf_counter()
n = 144
while True:
    H = n*(2*n-1)
    if ((-1+(1+8*H)**0.5)/2).is_integer() and ((1+(1+24*H)**0.5)/6).is_integer():
        print(H)
        break
    n += 1

stop = time.perf_counter()

print('Time elapsed:', stop-start)


