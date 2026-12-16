"""Readings for Lemmas 1 and 2: the lap of three half-turns, and the half-lap H.
Run: python3 readings/r1_lap.py"""
import cmath
import random

turn = cmath.exp(1j * cmath.pi)                    # one half-turn of pi
lap = turn ** 3                                     # one lap: three half-turns
print(f"one lap  = e^(3 i pi) = {lap.real:+.0f}: the reading is reversed")
print(f"two laps = e^(6 i pi) = {(lap * lap).real:+.0f}: the reading returns")

rng = random.Random(1)
n = 4
M = [[complex(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(n)] for _ in range(n)]
T = lambda A: [[A[j][i] for j in range(n)] for i in range(n)]
a, b = (1 + 1j) / 2, (1 - 1j) / 2
H = lambda A: [[a * A[i][j] + b * T(A)[i][j] for j in range(n)] for i in range(n)]
err = lambda A, B: max(abs(A[i][j] - B[i][j]) for i in range(n) for j in range(n))
print(f"H(H(M)) = M^T:        max error {err(H(H(M)), T(M)):.1e}")
print(f"H^4(M) = M:           max error {err(H(H(H(H(M)))), M):.1e}")
S = [[(M[i][j] + M[j][i]) / 2 for j in range(n)] for i in range(n)]
A = [[(M[i][j] - M[j][i]) / 2 for j in range(n)] for i in range(n)]
print(f"H fixes the shared part (M+M^T)/2:          max error {err(H(S), S):.1e}")
print(f"H turns the opposed part (M-M^T)/2 by i:    max error {err(H(A), [[1j * x for x in r] for r in A]):.1e}")
