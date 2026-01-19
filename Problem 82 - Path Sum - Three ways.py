import time
start = time.perf_counter()

# Opening the file containing the matrix data
with open('0081_matrix.txt', 'r') as f:
    data = f.readlines()

# Modyfying the matrix to appropriate form
for i in range(len(data)):
    data[i] = data[i].split(',')

for i in range(80):
    for j in range(80):
        data[i][j] = int(data[i][j])


def minimalpath(mat):
    m = len(mat)
    n = len(mat[0])
    
    # We use the matrix grid which stores the minimum sum starting at each entry
    # of the matrix.
    
    grid = mat[::-1]
    for i in range(m):
        grid[i] = grid[i][::-1]
    
    for j in range(1, n):
        subgrid = []
        for i in range(0, m):
            minimum = grid[i][j] + grid[i][j-1]
            total = grid[i][j]
            for k in range(1, m-i):
                total += grid[i+k][j]
                value = total + grid[i+k][j-1]
                if value < minimum:
                    minimum = value
            
            total = grid[i][j]
            for k in range(1, i+1):
                total += grid[i-k][j]
                value = total + grid[i-k][j-1]
                if value < minimum:
                    minimum = value
            
            subgrid.append(minimum)
        
        for i in range(m):
            grid[i][j] = subgrid[i]
            
    return min(grid[i][n-1] for i in range(m))
print(minimalpath(data))
stop = time.perf_counter()
print('Elapsed Time:', stop-start)




            
            
