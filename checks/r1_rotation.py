"""Checks for Lemma 1: the rotation by pi, its square root at pi/2 (the square root of NOT), and the uniform
weights it produces.  Run: python3 checks/r1_rotation.py"""
import cmath
import itertools

print(f"e^(i pi) = {cmath.exp(1j * cmath.pi).real:+.0f}; e^(3 i pi) = {cmath.exp(3j * cmath.pi).real:+.0f}; "
      f"e^(6 i pi) = {cmath.exp(6j * cmath.pi).real:+.0f}")
a, b = (1 + 1j) / 2, (1 - 1j) / 2
V = [[a, b], [b, a]]                                    # V = a I + b X
mul = lambda P, Q: [[sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
X = [[0, 1], [1, 0]]
err = lambda P, Q: max(abs(P[i][j] - Q[i][j]) for i in range(2) for j in range(2))
V2 = mul(V, V)
print(f"V^2 = X (NOT):              max error {err(V2, X):.1e}")
print(f"V^4 = I:                    max error {err(mul(V2, V2), [[1, 0], [0, 1]]):.1e}")
print(f"V|0> = ({V[0][0]:.2f}) |0> + ({V[1][0]:.2f}) |1>, weights {abs(V[0][0])**2:.2f} and {abs(V[1][0])**2:.2f}")
for n in (1, 3, 8):
    w = [1.0]
    for _ in range(n):
        w = [p * q for p in w for q in (abs(a) ** 2, abs(b) ** 2)]
    print(f"n = {n}: V applied to each of n bits from 0 gives weight 2^-n to every assignment: "
          f"{all(abs(p - 2 ** -n) < 1e-15 for p in w)}")
