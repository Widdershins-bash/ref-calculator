# project: REF and RREF calculator -- receive matrix A and return rref(A)
from matrix import Matrix

specific_test: list[list[float]] = [[2], [4], [6]]


def main() -> None:
    A: Matrix = Matrix(specific_test)

    print(f"Matrix A:\n{A}")
    print(f"rref(A):\n{A.rref()}")


if __name__ == "__main__":
    main()
