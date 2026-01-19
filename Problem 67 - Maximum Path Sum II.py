import time
start = time.perf_counter()

with open('0067_triangle.txt') as f:
    data = f.readlines()

N = len(data)

for i in range(N):
    data[i] = [int(j) for j in data[i].strip().split(' ')]


pyramid = [[0]*i for i in range(1, N+1)]
pyramid[-1] = data[-1]

for i in range(N-2, -1, -1):
    for j in range(i+1):
        pyramid[i][j] = data[i][j] + max(pyramid[i+1][j], pyramid[i+1][j+1])

print(pyramid[0][0])

stop = time.perf_counter()
print('Elapsed time:', stop-start)
