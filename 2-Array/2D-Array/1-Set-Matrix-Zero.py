def markInfinity(matrix,selectedRow,selectedCol):
    row = len(matrix)
    col = len(matrix[0])

    for r in range(0,row):
        if matrix[r][selectedCol] == 0:
            continue
        matrix[r][selectedCol] = float("inf")

    for c in range(0,col):
        if matrix[selectedRow][c] == 0:
            continue
        matrix[selectedRow][c] = float("inf")
    
    return matrix

def setMatrixZeroByBruteForce(matrix):
    row = len(matrix)
    col = len(matrix[0])

    for r in range(row):
        for c in range(col):
            if matrix[r][c] == 0:
                matrix = markInfinity(matrix,r,c)    

    for r in range(row):
        for c in range(col):
            if matrix[r][c] == float("inf"):
                matrix[r][c] = 0        
    
    for r in range(row):
        print(matrix[r])


matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
setMatrixZeroByBruteForce(matrix)



