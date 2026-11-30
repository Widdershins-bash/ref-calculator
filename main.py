# project: REF and RREF calculator -- receive matrix A and return rref(A)
from matrix import Matrix
from random import randint


def create_random_matrix(rows: int = 10, columns: int = 10, zero_salt: bool = True) -> list[list[float]]:
    rand_matrix: list[list[float]] = [[randint(-99, 99) for _ in range(columns)] for _ in range(rows)]
    if zero_salt:
        # convert ~ 1/3 of entries into zeros
        for _ in range((rows * columns) // 3):
            rand_matrix[randint(0, rows - 1)][randint(0, columns - 1)] = 0

    return rand_matrix


def main() -> None:
    big: tuple[int, int] = (100, 100)
    dimensions: tuple[int, int] = (randint(5, 9), randint(6, 11))
    A: Matrix = Matrix(create_random_matrix(*dimensions))

    print(f"Matrix A:\n{A}")
    print(f"ref(A):\n{A.ref()}")
    print(f"rref(A):\n{A.rref()}")
    print(f"\nMATRIX DIMENSIONS: {", ".join(map(str, dimensions))}")


if __name__ == "__main__":
    main()
