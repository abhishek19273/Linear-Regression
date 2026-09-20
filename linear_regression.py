from matrix_math import MatrixMath


class NotValidMatrix(Exception):
    pass


class LinearRegression:
    def __init__(self, learning_rate: float = 0.01, epochs: int = 1000) -> None:
        self.learning_rate: float = learning_rate
        self.epochs: int = epochs
        self.parameters: list[list[float]] = []

    def theta_predictions(self, input: list[list[float]]) -> list[list[float]]:
        matrix_math = MatrixMath(matrix=input)
        return matrix_math.dot(dot_matrix=self.parameters, dot_matrix_col=1)

    def predictions_errors(
        self, theta_predictions: list[list[float]], Y: list[list[float]]
    ) -> list[list[float]]:
        m = len(theta_predictions)
        error = [[0.0] for _ in range(m)]
        for row in range(m):
            error[row][0] = theta_predictions[row][0] - Y[row][0]
        return error

    def compute_theta_diff(
        self,
        param_index: int,
        predictions_errors: list[list[float]],
        X: list[list[float]],
    ) -> float:
        total_error: float = 0.0
        for index, err in enumerate(predictions_errors):
            total_error += err[0] * X[index][param_index]
        return (total_error / len(X)) * self.learning_rate

    def fit(self, X: list[list[float]], Y: list[list[float]]) -> list[float]:
        if len(X) != len(Y):
            raise NotValidMatrix(
                f"The number of rows in X and Y are not equal. Num X rows : {len(X)} , Num Y rows : {len(Y)}"
            )
        loss_history: list[float] = []
        m = len(X)
        n = len(X[0])
        self.parameters = [[0] for _ in range(n + 1)]
        for row in X:
            row.insert(0, 1)
        for _ in range(self.epochs):
            # Predicting the values with the new parameters.
            predictions = self.theta_predictions(X)
            # Finding the errors across each row of observaltion on the new predicted values.
            predict_errors = self.predictions_errors(theta_predictions=predictions, Y=Y)
            # Appending average error to the loss_history to make sure that we are improving.
            loss_history.append(sum([err[0] ** 2 for err in predict_errors]) / (2 * m))
            # Each weight update required for next improvement cycle.
            updates = [0.0] * (n + 1)

            for param_index in range(n + 1):
                # finding the tweak required in one weight across the same column considering the different rows.
                updates[param_index] = self.compute_theta_diff(
                    param_index=param_index,
                    predictions_errors=predict_errors,
                    X=X,
                )

            for param_index in range(n + 1):
                self.parameters[param_index][0] -= updates[param_index]
        return loss_history

    def predict(self, X: list[list[float]]) -> list[list[float]]:
        for row in X:
            row.insert(0, 1)
        return MatrixMath(matrix=X).dot(dot_matrix=self.parameters, dot_matrix_col=1)


if __name__ == "__main__":
    learning_rate = float(input("Enter the learning_rate : "))
    epochs = int(input("Enter the number of epochs : "))

    row = int(input("Enter the number of rows or training examples : "))
    col = int(input("Enter the number of colums or features  : "))
    X = [[0.0] * col for _ in range(row)]
    for i in range(row):
        for j in range(col):
            X[i][j] = float(
                input(f"Enter the {i + 1}th row , {j + 1}th column value : ")
            )
    Y = [[0.0] * 1 for _ in range(row)]
    for i in range(row):
        Y[i][0] = float(input(f"Enter the {i + 1}th outcome"))

    linear_regression = LinearRegression(learning_rate=learning_rate, epochs=epochs)
    _ = linear_regression.fit(X=X, Y=Y)
    print("**********************Model has been fit**********************")
    print(linear_regression.parameters)
    print("**********************Model Paramenters **********************")
    while True:
        to_predict = [[0.0] * col]
        for to_col in range(col):
            to_predict[0][to_col] = float(
                input(f"Enter the value of feature {to_col + 1} : ")
            )
        print(linear_regression.predict(X=to_predict))
