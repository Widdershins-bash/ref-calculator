import pytest
from matrix import Matrix

RREF_CASES = [
    ("identity 3x3", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
    ("1x1", [[5]], [[1]]),
    ("single row", [[2, 4, 6]], [[1, 2, 3]]),
    ("single column", [[2], [4], [6]], [[1], [0], [0]]),
    ("zero row in middle", [[1, 2], [0, 0], [3, 4]], [[1, 0], [0, 1], [0, 0]]),
    ("all zeros", [[0, 0], [0, 0]], [[0, 0], [0, 0]]),
    ("tall 4x2", [[1, 2], [3, 4], [5, 6], [7, 8]], [[1, 0], [0, 1], [0, 0], [0, 0]]),
    ("needs swap after elimination", [[1, 1, 1], [1, 1, 2], [1, 2, 3]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
    ("duplicate rows", [[1, 2, 3], [1, 2, 3], [4, 5, 6]], [[1, 0, -1], [0, 1, 2], [0, 0, 0]]),
    # Row 2 is exactly 3 * row 1, but in floats it comes out ~2.2e-16 instead of 0
    ("float noise", [[0.1, 0.2, 0.3], [0.3, 0.6, 0.9], [1, 0, 1]], [[1, 0, 1], [0, 1, 1], [0, 0, 0]]),
    ("pivot not at col 0", [[0, 0, 1], [0, 1, 1], [0, 2, 3]], [[0, 1, 0], [0, 0, 1], [0, 0, 0]]),
]


# TODO: write your test functions below


# very generalized for now
@pytest.mark.parametrize("name, given, expected", RREF_CASES, ids=[case[0] for case in RREF_CASES])
def test_rref(name, given, expected):
    for case in RREF_CASES:
        assert Matrix(given).rref().matrix == [pytest.approx(row) for row in expected]
