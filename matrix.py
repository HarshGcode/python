def input_matrix(rows, cols):
    matrix = []
    print(f"Enter the elements row-wise (total {rows * cols} elements):")
    for i in range(rows):
        row = []
        for j in range(cols):
            element = int(input(f"Enter element [{i+1}, {j+1}]: "))
            row.append(element)
        matrix.append(row)
    return matrix


def print_matrix(matrix):
    print("The matrix is:")
    for row in matrix:
        print(" ".join(map(str, row)))

# M
if __name__ == "__main__":
    # dimension
    i = int(input("Enter rows: "))
    j = int(input("Enter columns: "))

    # i and j
    matrix = input_matrix(i, j)

    
    print_matrix(matrix)