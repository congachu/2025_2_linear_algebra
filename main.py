def print_matrix(matrix):
    for row in range(len(matrix)):
        print("[", end=" ")
        for col in range(len(matrix[row])):
            print(f"{matrix[row][col]:8.0f}", end=' ')
        print(" "*8 + "]")

# 행렬식
def det(maxtrix: list):
    result = 0
    for i in range(3):
        result += maxtrix[0][i%3] * maxtrix[1][(i+1)%3] * maxtrix[2][(i+2)%3]
    for j in range(3):
        result -= maxtrix[2][j%3] * maxtrix[1][(j+1)%3] * maxtrix[0][(j+2)%3]
    return result

# 유일해
def lu(matrix: list, b: list):
    u = [[0 for i in range(3)] for j in range(3)]
    l = [[0 for i in range(3)] for j in range(3)]

    for row in range(3):
        for col in range(3):
            if row == col:
                l[row][col] = 1
            if row == 0:
                u[row][col] = matrix[row][col]
            elif row > 0 and col == 0:
                l[row][col] = matrix[row][col] // u[0][0]
            elif row == 1:
                u[row][col] = matrix[row][col]-(l[row][0]*u[row-1][col])
            else:
                if col == 1:
                    l[row][col] = (matrix[row][col]-(l[row][0]*u[0][col]))//u[1][col]
                else:
                    u[row][col] = matrix[row][col]-(l[row][0]*u[0][col])-(l[row][1]*u[1][col])
    y = [0] * 3
    for i in range(3):
        s = b[i]
        for j in range(i):
            s -= l[i][j] * y[j]
        y[i] = s // l[i][i]

    x = [0] * 3
    for i in range(3 - 1, -1, -1):  # 아래에서 위로
        s = y[i]
        for j in range(i + 1, 3):
            s -= u[i][j] * x[j]
        x[i] = s // u[i][i]

    print("기존 행렬")
    print_matrix(matrix)
    print("상삼각 행렬")
    print_matrix(u)
    print("하삼각 행렬")
    print_matrix(l)
    print("해")
    print(x)



# 부정 or 불능
def rref(matrix: list, b: list):
    pass

if __name__ == '__main__':
    print("3x3 계수행렬을 줄바꿈과 공백으로 구분하여 입력")
    matrix = [0 for i in range(3)]
    for row in range(3):
        matrix[row] = list(map(int, input().split()))

    print("상수항 벡터값 3개를 공백으로 구분하여 입력")
    b = list(map(int, input().split()))

    if det(matrix) == 0:
        rref(matrix, b)
    else:
        lu(matrix, b)
