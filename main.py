# project: REF and RREF calculator -- receive matrix A and return rref(A)
from matrix import Matrix

specific_test: list[list[float]] = [[0.1, 0.2, 0.3], [0.3, 0.6, 0.9], [1, 0, 1]]


def main() -> None:
    A: Matrix = Matrix(specific_test)

    print(f"Matrix A:\n{A}")
    print(f"ref(A):\n{A.ref()}")
    print(f"rref(A):\n{A.rref()}")


if __name__ == "__main__":
    main()
