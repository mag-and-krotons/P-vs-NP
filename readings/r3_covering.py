"""Readings for Proposition 5: the falsifying subcubes, written by F's own symbols, cover the cube exactly when
F is unsatisfiable.  Run: python3 readings/r3_covering.py"""
from common import balanced_sample, subcube

n = 8
N = 1 << n
pool = balanced_sample(n, 3, (8, 40), 300, seed=3)
ok = 0
for sat, group in pool.items():
    for F in group:
        Q = [subcube(C) for C in F]                                   # one pass over the symbols of F
        covered = sum(any(all(((x >> v) & 1) == s for v, s in q.items()) for q in Q) for x in range(N))
        ok += ((covered == N) == (not sat))
print(f"the subcubes Q(C) cover all {N} assignments exactly when F is unsatisfiable: {ok}/600")
