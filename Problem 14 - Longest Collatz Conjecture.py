import time

start_time = time.perf_counter()

lim = 1000000
maximum_count = 0
num_max = 1

for n in range(lim, 0, -1):
    num = n
    count = 1
    while num > 1:
        if num%2 == 0:
            num = num//2
        else:
            num = num*3 + 1
        
        count += 1
    
    if count > maximum_count:
        num_max = n
        maximum_count = count

print(f'Number with maximum Chain: {num_max}')

end_time = time.perf_counter()
total_time = end_time - start_time

print(f'Elapsed time: {total_time:.4f} sec')
