#!/usr/bin/env python3
"""Independent algebraic verification of Eisold_Stirling_Mirror_Addendum.pdf."""
import math
import sympy as sp

n, X = sp.symbols("n X")

P2 = sp.Rational(1, 48) * n * (n - 1) * (n - 2)**2 * (n - 3)**2
P1 = sp.Rational(1, 48) * n**2 * (n - 1)**2 * (n - 2) * (n - 3)
assert sp.simplify(P1 - P2.subs(n, 3 - n)) == 0, "Mirror identity failed"
print("PASS: Mirror identity P1(n) == P2(3 - n)")

f = (X + 2) * (X + 1) * X**2 * (X - 1)**2 + 6
expected_points = [
    (-3, 42), (-2, 6), (-1, 6), (0, 6), (1, 6), (2, 18), (3, 66), (12, 4362)
]
for x_val, z_val in expected_points:
    lhs = z_val**2
    rhs = int(6 * f.subs(X, x_val))
    assert lhs == rhs, f"Curve check failed at x={x_val}: {lhs} != {rhs}"
    assert math.isqrt(rhs) == z_val
print(f"PASS: All {len(expected_points)} positive x-pairs (16 signed affine points) satisfy z^2 = 6f(x)")

# Check Stirling values for n >= 4
for nv, mv, val in [(4, 1, 1), (5, 5, 15), (14, 363, 66066)]:
    assert int(P2.subs(n, nv)) == val
    assert mv * (mv + 1) // 2 == val
print("PASS: Second-kind corollary values S(n, n-3) = T_m verified: (4,1)=1, (5,5)=15, (14,363)=66066")

assert int(P1.subs(n, 4)) == 6
assert 3 * 4 // 2 == 6
print("PASS: First-kind corollary value c(4, 1) = T_3 = 6 verified")

# Check Section 4 loose upper bound
actual_log = 1564 * math.log(10)
assert actual_log < 4692
print(f"PASS: 1564 * ln(10) = {actual_log:.2f} < 4692 (loose upper bound holds)")
print("VERIFICATION_PASS: static algebra & explicit points")
