import sympy as sp

matrix = sp.Matrix([
    [1,  2, -1],
    [2,  3,  1],
    [3,  5,  0]
])

rref_matrix, pivots = matrix.rref()

print("RREF Matrix:")
sp.pprint(rref_matrix)
print("\nPivot Columns:", pivots)
