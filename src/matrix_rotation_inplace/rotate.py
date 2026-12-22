"""NxN matrix 90-degree rotation, built from scratch, entirely
in place (O(1) extra space, not a new matrix): rotates the matrix
by processing it as concentric square "layers" (rings), each
rotated via four-way cyclic swaps of corresponding elements -
rather than the simpler but O(n^2)-extra-space approach of building
a brand new rotated matrix."""

from __future__ import annotations

__all__ = ["rotate_clockwise", "rotate_counterclockwise", "RotationError"]


class RotationError(ValueError):
    pass


def _validate_square(matrix: list[list]) -> int:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise RotationError("matrix must be square (NxN) to rotate in place")
    return n


def rotate_clockwise(matrix: list[list]) -> None:
    """Rotates `matrix` 90 degrees clockwise, in place.

    For each layer (ring) from the outermost going inward, and for
    each position along that layer's top edge, four elements - top,
    right, bottom, left, one from each of the four sides at the
    corresponding rotated offset - are cycled into each other's
    positions using a single temporary variable, the same technique
    used to rotate a cycle of any length without an auxiliary
    array: save one value, overwrite it with the next one in the
    cycle, and so on back around to where the saved value is
    finally placed.
    """
    n = _validate_square(matrix)

    for layer in range(n // 2):
        first, last = layer, n - 1 - layer
        for i in range(first, last):
            offset = i - first

            top = matrix[first][i]
            matrix[first][i] = matrix[last - offset][first]
            matrix[last - offset][first] = matrix[last][last - offset]
            matrix[last][last - offset] = matrix[i][last]
            matrix[i][last] = top


def rotate_counterclockwise(matrix: list[list]) -> None:
    """Rotates `matrix` 90 degrees counterclockwise, in place -
    implemented as the exact mirror image of `rotate_clockwise`'s
    four-way cycle, running the same cycle in the opposite
    direction rather than calling `rotate_clockwise` three times
    (which would work but do three times the work)."""
    n = _validate_square(matrix)

    for layer in range(n // 2):
        first, last = layer, n - 1 - layer
        for i in range(first, last):
            offset = i - first

            top = matrix[first][i]
            matrix[first][i] = matrix[i][last]
            matrix[i][last] = matrix[last][last - offset]
            matrix[last][last - offset] = matrix[last - offset][first]
            matrix[last - offset][first] = top
