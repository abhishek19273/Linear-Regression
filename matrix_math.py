class MatrixMath:
    def __init__(self, matrix: list[list[float]]) -> None:
        self.matrix: list[list[float]] = matrix
        self.n: int = len(matrix)
        self.m: int = len(matrix[0])

    def transpose(self) -> None:
        transpose_matrix = [[0.0] * self.n for _ in range(self.m)]
        for row in range(self.n):
            for col in range(self.m):
                transpose_matrix[col][row] = self.matrix[row][col]
        print(transpose_matrix)

    def dot(
        self, dot_matrix: list[list[float]], dot_matrix_col: int
    ) -> list[list[float]]:
        ans = [[0.0] * dot_matrix_col for _ in range(self.n)]
        for row in range(self.n):
            for col in range(dot_matrix_col):
                for k in range(self.m):
                    ans[row][col] += self.matrix[row][k] * dot_matrix[k][col]
        return ans


if __name__ == "__main__":
    print("***************************Matrix Math******************************")
    row = int(input("Enter the number of rows : "))
    col = int(input("Enter the number of colums : "))
    matrix = [[0.0] * col for _ in range(row)]
    for i in range(row):
        for j in range(col):
            matrix[i][j] = float(
                input(f"Enter the {i + 1}th row , {j + 1}th column value : ")
            )
    matrix_math = MatrixMath(matrix=matrix)
    while True:
        choice = int(
            input(
                "Please enter the choice of operation \n 1. Transpose \n 2. Dot Multiplication"
            )
        )
        match choice:
            case 1:
                matrix_math.transpose()
            case 2:
                dot_matrix_col = int(
                    input("Enter the number of columns in second matrix : ")
                )
                dot_matrix = [[0.0] * dot_matrix_col for _ in range(col)]
                for i in range(col):
                    for j in range(dot_matrix_col):
                        dot_matrix[i][j] = float(
                            input(
                                f"Enter the {i + 1}th row , {j + 1}th column value : "
                            )
                        )
                matrix_math.dot(dot_matrix=dot_matrix, dot_matrix_col=dot_matrix_col)
            case _:
                print("Please enter a valid choice.")
