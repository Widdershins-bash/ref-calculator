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
        self.tmp_matrix: list[list[float]] = [row.copy() for row in self.matrix]

    def __repr__(self) -> str:
        display: str = ""
        for row in self.matrix:
            # adding 0.0 fixes the signed integer error
            display += f"| {', '.join(f'{round(x, 2) + 0.0:<6.2f}' for x in row)} |\n"
        return display

    def _round_matrix_values(self, matrix: list[list[float]], places: int = 5) -> list[list[float]]:
        rounded_matrix: list[list[float]] = [[round(value, places) + 0.0 for value in row] for row in matrix]
        return rounded_matrix

    def ref(self) -> "Matrix":
        """
        return the upper-triangular matrix U
        """
        self._perform_row_swaps()
        for row_idx in range(self.__n):
            current_row: list[float] = self.tmp_matrix[row_idx]
            pivot_col: int = self._find_pivot(current_row)
            if pivot_col == self.INT_ZERO_ROW:
                break

            # perform row operations on every row below the current row
            current_pivot: float = current_row[pivot_col]
            for next_row_idx in range(row_idx + 1, self.__n):
                pivot_multiplier: float = self.tmp_matrix[next_row_idx][pivot_col] / current_pivot
                for col_idx in range(pivot_col, self.__m):
                    self.tmp_matrix[next_row_idx][col_idx] -= self.tmp_matrix[row_idx][col_idx] * pivot_multiplier

            self._perform_critical_swap(row_idx, pivot_col)

        return Matrix(self.tmp_matrix)

    def rref(self) -> "Matrix":
        """
        return a fully reduced matrix
        - works with augmented matrices and free variables
        """
        self.ref()
        for i, row in enumerate(self.tmp_matrix[::-1]):
            reverse_row: int = self.__n - i - 1

            pivot_col: int = self._find_pivot(row)
            if pivot_col == self.INT_ZERO_ROW:
                continue

            # divide row by its pivot column value
            for j in range(self.__m - 1, pivot_col - 1, -1):
                self.tmp_matrix[reverse_row][j] /= row[pivot_col]

            # upward row reduction
            for k in range(reverse_row - 1, -1, -1):
                pivot_multiplier: float = self.tmp_matrix[k][pivot_col] / row[pivot_col]

                for l in range(pivot_col, self.__m):
                    self.tmp_matrix[k][l] -= self.tmp_matrix[reverse_row][l] * pivot_multiplier

        return Matrix(self.tmp_matrix)._perform_row_swaps()

    # ASSIGNMENT REQUIREMENT: modified selection sort
    def _perform_row_swaps(self) -> "Matrix":
        row_pivots: list[int] = []
        swap_matrix: list[list[float]] = []

        for row in self.tmp_matrix:
            row_pivots.append(self._find_pivot(row))

        for i in range(self.__m):
            while True:
                try:
                    curr_idx: int = row_pivots.index(i)
                except ValueError:
                    break

                swap_matrix.append(self.tmp_matrix[curr_idx].copy())
                row_pivots[curr_idx] = self.INT_FOUND_PIVOT

        # add remaining zero rows
        for _ in range(self.__n - len(swap_matrix)):
            swap_matrix.append([0 for _ in range(self.__m)])

        self.tmp_matrix = [row.copy() for row in swap_matrix]
        return Matrix(self.tmp_matrix)

    # swaps one row instead of all for optimization
    def _perform_critical_swap(self, s_row_idx: int, s_col_idx: int) -> None:
        max_pivot_idx: int = s_row_idx
        for i, row in enumerate(self.tmp_matrix[s_row_idx + 1 : :]):
            if abs(row[s_col_idx]) > self.NEW_ZERO:
                max_pivot_idx += i + 1
                tmp_row: list[float] = self.tmp_matrix[s_row_idx]
                self.tmp_matrix[s_row_idx] = self.tmp_matrix[max_pivot_idx]
                self.tmp_matrix[max_pivot_idx] = tmp_row
                return

    def _clear_tmp(self) -> None:
        self.tmp_matrix.clear()

    def _find_pivot(self, row: list[float]) -> int:
        for i, value in enumerate(row):
            if abs(value) > self.NEW_ZERO:
                return i
        # no pivots | row contains all zeros
        return self.INT_ZERO_ROW
