import time
start = time.perf_counter()
with open('0089_roman.txt', 'r') as f:
    content = f.readlines()

for i in range(len(content)):
    content[i] = content[i].strip()




def minimal(st):
    
    x = st
    x = x.replace('IIII', 'IV')
    x = x.replace('VIV', 'IX')
    x = x.replace('XXXX', 'XL')
    x = x.replace('LXL', 'XC')
    x = x.replace('CCCC', 'CD')
    x = x.replace('DCD', 'CM')
    
    return x


def saved(data):
    total = 0
    for x in data:
        total += len(x) - len(minimal(x))
    
    print(total)

print(lenf(content))
stop = time.perf_counter()
print('Elapsed time:', stop-start)
