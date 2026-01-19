import time
start = time.perf_counter()

from math import log
with open('0099_base_exp.txt', 'r') as f:
    content = f.readlines()

for i in range(len(content)):
    content[i] = content[i].strip().split(',')

maximum = 0
maxline = 0

for i in range(len(content)):
    num = log(int(content[i][0])) * int(content[i][1])
    if num > maximum:
        maximum = num
        maxline = i+1

print(maxline)

stop = time.perf_counter()
print('Elapsed time:', stop-start)

    