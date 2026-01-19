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

# Function which calculates the minimal path
def minimalpath(mat):
    m = len(mat)
    n = len(mat[0])
    
    # Grid contains the minimal path of the submatrix
    grid = mat[::-1]
    for i in range(m):
        grid[i] = grid[i][::-1]
    
        
    for j in range(1, n):
        grid[0][j] += grid[0][j-1]
    
    for i in range(1, m):
        grid[i][0] += grid[i-1][0]
        
    for i in range(1, m):
        for j in range(1, n):
            grid[i][j] +=  min(grid[i][j-1], grid[i-1][j])
    
    return grid[m-1][n-1]
print(minimalpath(data))

stop = time.perf_counter()
print('Elapsed time', stop-start)


