"""Checks for Theorem 2: F and its negation, their sum and cancellation, and the density under uniform weights.
Run: python3 checks/r2_density.py"""
from common import balanced_sample, value

n = 8
N = 1 << n
pool = balanced_sample(n, 3, (8, 40), 300, seed=3)
ok_sum = ok_cancel = ok_density = ok_decide = 0
for sat, group in pool.items():
    for F in group:
        f = [1 - 2 * value(F, x) for x in range(N)]               # +-1 form: -1 where F = 1
        g = [-y for y in f]                                         # rotation by pi: the +-1 form of not-F
        k = sum(value(F, x) for x in range(N))
        dF = k / N
        dnotF = sum(1 - value(F, x) for x in range(N)) / N
        ok_sum += abs(dF + dnotF - 1) < 1e-15
        ok_cancel += all(y + z == 0 for y, z in zip(f, g))
        ok_density += abs(sum(f) / N - (1 - 2 * dF)) < 1e-15        # mean of f under uniform weights = 1 - 2 d(F)
        ok_decide += ((dF > 0) == sat)
print(f"d(F) + d(not F) = 1:                         {ok_sum}/600")
print(f"f + (f rotated by pi) = 0 at every point:   {ok_cancel}/600")
print(f"mean of f under uniform weights = 1 - 2 d(F): {ok_density}/600")
print(f"F satisfiable exactly when d(F) > 0:         {ok_decide}/600")
