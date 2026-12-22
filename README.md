# matrix-rotation-inplace

NxN matrix 90-degree rotation, built entirely from scratch, fully
in place: rotates by processing the matrix as concentric square
layers (rings), each rotated via four-way cyclic swaps, using O(1)
extra space rather than allocating a new matrix.

## Decisions worth knowing

- **Each ring is rotated via a single temporary variable cycling
  four values through each other's positions** - top, right,
  bottom, left - the standard technique for rotating any cycle in
  place: save one value, overwrite it with the next one in the
  cycle, and so on back around to where the saved value is finally
  placed. This is what makes the rotation possible with O(1) extra
  space instead of the O(n^2) a "build a new rotated matrix"
  approach would need.
- **Counterclockwise rotation runs the same four-way cycle in the
  opposite direction**, rather than calling the clockwise rotation
  three times (which would also work, correctly, but do three
  times the work for the same result).
- **Only square (NxN) matrices can be rotated in place** - a
  rectangular matrix's rotated shape has swapped dimensions, which
  cannot fit back into the original matrix's own rows without
  reallocating it, so `RotationError` is raised instead of
  silently producing a wrong result.

## Usage

```python
from matrix_rotation_inplace import rotate_clockwise, rotate_counterclockwise

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rotate_clockwise(matrix)
# matrix is now [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a sprite-rotation
scenario, the rotation identities (four clockwise rotations return
to the original; clockwise then counterclockwise is the identity),
validation, and 150 random matrices matched against an independent
index-mapping formula applied to a copy.

- `test_many_random_matrices_match_an_index_mapping_reference` is
  the strongest available correctness check - confirming the
  in-place swaps never corrupt a value before another position in
  the same cycle has read it, verified against a completely
  different (non-in-place) rotation formula.
- The two rotation-identity tests are a strong structural
  invariant that any correct rotation implementation must satisfy,
  independent of any specific expected-output example.

## Known limitations

- Only square matrices are supported; rotating a rectangular
  matrix would require a new matrix of swapped dimensions, which
  is out of scope for an in-place operation.
