from typing import Any


class Matrix:

    # helpful flags
    INT_ZERO_ROW: int = -2
    INT_FOUND_PIVOT: int = -1
    NEW_ZERO: float = 1e-9

    def __init__(self, matrix: list[list[float]]) -> None:
        self.matrix: list[list[float]] = matrix
        self.__n = len(self.matrix)
        self.__m = len(self.matrix[0])

        # prepare matrix for operations
        self.tmp_matrix: list[list[float]] = []

    def __repr__(self) -> str:
        display: str = ""
        for row in self.matrix:
            # adding 0.0 fixes the signed integer error
            display += f"| {', '.join(f'{round(x, 2) + 0.0:<6.2f}' for x in row)} |\n"
        return display

    def _set_dummy_matrix(self) -> None:
        self.tmp_matrix.clear()
        self.tmp_matrix = [row.copy() for row in self.matrix]

    def ref(self) -> "Matrix":
        """
        return the upper-triangular matrix U
        """
        self._set_dummy_matrix()
        pivot_col: int = 0
        for row_idx in range(self.__n):
            pivot_col = self._perform_critical_swap(row_idx, pivot_col)
            if pivot_col == self.INT_ZERO_ROW:
                break

            # perform row operations on every row BELOW the current row
            for next_row_idx in range(row_idx + 1, self.__n):
                pivot_multiplier: float = self.tmp_matrix[next_row_idx][pivot_col] / self.tmp_matrix[row_idx][pivot_col]
                for col_idx in range(pivot_col, self.__m):
                    self.tmp_matrix[next_row_idx][col_idx] -= self.tmp_matrix[row_idx][col_idx] * pivot_multiplier

        return Matrix(self.tmp_matrix)

    def rref(self) -> "Matrix":
        """
        return a fully reduced matrix
        - works with augmented matrices and free variables
        """
        self._set_dummy_matrix()
        pivot_col: int = 0
        for row_idx in range(self.__n):
            pivot_col = self._perform_critical_swap(row_idx, pivot_col)
            if pivot_col == self.INT_ZERO_ROW:
                break

            # divide row by its pivot column value
            for j in range(self.__m - 1, pivot_col - 1, -1):
                self.tmp_matrix[row_idx][j] /= self.tmp_matrix[row_idx][pivot_col]

            # perform row operations on every row BELOW AND ABOVE the current row
            for next_row_idx in range(self.__n):
                if next_row_idx == row_idx:
                    continue
                pivot_multiplier: float = self.tmp_matrix[next_row_idx][pivot_col] / self.tmp_matrix[row_idx][pivot_col]
                for col_idx in range(pivot_col, self.__m):
                    self.tmp_matrix[next_row_idx][col_idx] -= self.tmp_matrix[row_idx][col_idx] * pivot_multiplier

        return Matrix(self.tmp_matrix)

    # ASSIGNMENT REQUIREMENT: modified selection sort
    # swaps one row instead of all for optimization
    def _perform_critical_swap(self, s_row_idx: int, s_col_idx: int) -> int:
        """
        return the current column index | or zeros only below
        """
        max_pivot_row: int = s_row_idx
        for col_idx in range(self.__m - s_col_idx):
            for i, row in enumerate(self.tmp_matrix[s_row_idx::]):
                if self._compare_to_zero(row[s_col_idx + col_idx]):
                    max_pivot_row += i
                    # row swap
                    tmp_row: list[float] = self.tmp_matrix[s_row_idx]
                    self.tmp_matrix[s_row_idx] = self.tmp_matrix[max_pivot_row]
                    self.tmp_matrix[max_pivot_row] = tmp_row
                    return col_idx + s_col_idx
        return self.INT_ZERO_ROW

    def _compare_to_zero(self, value: float) -> bool:
        if abs(value) > self.NEW_ZERO:
            return True
        return False
