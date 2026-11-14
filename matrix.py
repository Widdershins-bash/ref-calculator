from typing import Any


class Matrix:

    # helpful flags
    INT_ZERO_ROW: int = -2
    INT_FOUND_PIVOT: int = -1

    def __init__(self, matrix: list[list[float]]) -> None:
        self.matrix: list[list[float]] = matrix
        self.__n = len(self.matrix)
        self.__m = len(self.matrix[0])

        self.tmp_matrix: list[list[float]] = []

    def __repr__(self) -> str:
        display: str = ""
        for row in self.matrix:
            display += f"| {', '.join(f'{x:<6.2f}' for x in row)} |\n"
        return display

    def ref(self) -> "Matrix":
        self._perform_row_swaps()
        for i, row in enumerate(self.tmp_matrix):
            pivot_col: int = self._find_pivot(row)
            if pivot_col == self.INT_ZERO_ROW:
                break

            current_pivot: float = row[pivot_col]
            for j in range(i + 1, self.__n):
                pivot_multiplier: float = self.tmp_matrix[j][pivot_col] / current_pivot
                for k in range(pivot_col, self.__m):
                    self.tmp_matrix[j][k] -= self.tmp_matrix[i][k] * pivot_multiplier

        return Matrix(self.tmp_matrix)

    def rref(self) -> "Matrix":
        self.ref()
        for i, row in enumerate(self.tmp_matrix[::-1]):
            reverse_row: int = self.__n - i - 1

            pivot_col: int = self._find_pivot(row)
            if pivot_col == self.INT_ZERO_ROW:
                break

            for j in range(self.__m - 1, pivot_col - 1, -1):
                self.tmp_matrix[reverse_row][j] /= row[pivot_col]

            for k in range(reverse_row - 1, -1, -1):
                pivot_multiplier: float = self.tmp_matrix[k][pivot_col] / row[pivot_col]

                for l in range(pivot_col, self.__m):
                    self.tmp_matrix[k][l] -= self.tmp_matrix[reverse_row][l] * pivot_multiplier
        return Matrix(self.tmp_matrix)

    # ASSIGNMENT REQUIREMENT: modified insertion sort
    def _perform_row_swaps(self) -> "Matrix":
        self.tmp_matrix.clear()
        row_pivots: list[int | Any] = []

        for row in self.matrix:
            row_pivots.append(self._find_pivot(row))
        for i in range(self.__m):
            while True:
                try:
                    curr_idx: int = row_pivots.index(i)
                except ValueError:
                    break
                self.tmp_matrix.append(self.matrix[curr_idx].copy())
                row_pivots[curr_idx] = self.INT_FOUND_PIVOT

        # add remaining zero rows
        for _ in range(self.__n - len(self.tmp_matrix)):
            self.tmp_matrix.append([0 for _ in range(self.__m)])

        return Matrix(self.tmp_matrix)

    def __check_for_value_in_list(self, list: list, value: Any) -> int | None:
        while True:
            try:
                return list.index(value)
            except ValueError:
                break

    def _find_pivot(self, row: list[float]) -> int:
        for i, value in enumerate(row):
            if value != 0:
                return i
        # no pivots | row contains all zeros
        return self.INT_ZERO_ROW
