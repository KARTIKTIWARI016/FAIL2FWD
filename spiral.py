def spiral_matrix(matrix):
    result = []
    while matrix:
        result += matrix.pop(0)
        if matrix and matrix[0]:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result += matrix.pop()[::-1]
        if matrix and matrix[0]:
            for row in reversed(matrix):
                result.append(row.pop(0))
    return result

rows = int(input("Enter number of rows:\n"))
matrix = []
print("Enter each row separated by space:")
for _ in range(rows):
    matrix.append(list(map(int, input().split())))
print("Spiral Order:", spiral_matrix(matrix))
