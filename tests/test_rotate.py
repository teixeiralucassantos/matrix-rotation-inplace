import copy
import random

import pytest

from matrix_rotation_inplace import RotationError, rotate_clockwise, rotate_counterclockwise


def _brute_force_rotate_clockwise(matrix):
    n = len(matrix)
    return [[matrix[n - 1 - c][r] for c in range(n)] for r in range(n)]


class TestKnownExamples:
    def test_a_classic_3x3_clockwise_rotation(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        rotate_clockwise(matrix)
        assert matrix == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    def test_a_classic_3x3_counterclockwise_rotation(self):
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        rotate_counterclockwise(matrix)
        assert matrix == [[3, 6, 9], [2, 5, 8], [1, 4, 7]]

    def test_a_single_cell_matrix_is_unchanged(self):
        matrix = [[5]]
        rotate_clockwise(matrix)
        assert matrix == [[5]]


class TestRotationIdentities:
    def test_four_clockwise_rotations_return_to_the_original(self):
        matrix = [[1, 2], [3, 4]]
        original = copy.deepcopy(matrix)
        for _ in range(4):
            rotate_clockwise(matrix)
        assert matrix == original

    def test_clockwise_then_counterclockwise_returns_to_the_original(self):
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
        original = copy.deepcopy(matrix)
        rotate_clockwise(matrix)
        rotate_counterclockwise(matrix)
        assert matrix == original


class TestValidation:
    def test_a_non_square_matrix_is_rejected(self):
        with pytest.raises(RotationError):
            rotate_clockwise([[1, 2], [3, 4, 5]])


class TestRandomStressAgainstBruteForce:
    def test_many_random_matrices_match_an_index_mapping_reference(self):
        """The core correctness property: the layer-by-layer
        four-way cyclic swap must produce exactly the same result
        as a direct index-mapping formula (new[r][c] = old[n-1-c][r])
        applied fresh to a copy - confirming the in-place swaps
        never corrupt a value before it has been read by another
        position in the same cycle."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(1, 6)
            matrix = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
            expected = _brute_force_rotate_clockwise(matrix)
            working = copy.deepcopy(matrix)
            rotate_clockwise(working)
            assert working == expected
