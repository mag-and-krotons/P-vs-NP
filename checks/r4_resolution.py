"""Checks for Proposition 5: combining two clauses that clash at exactly one variable (resolution) never
refutes a satisfiable formula, and run to closure it refutes every unsatisfiable one.
Also: with every derived clause kept at width at most 3, the results on random 3-CNF near the threshold.
Run: python3 checks/r4_resolution.py [largest n, default 30]"""
import random
import sys
import time
from common import balanced_sample, dpll, random_cnf, resolve_closure


pool = balanced_sample(8, 3, (8, 40), 300, seed=3)
print("8 variables, 300 satisfiable and 300 unsatisfiable formulas")
for bound in (None, 3):
    sat_ok = sum(not resolve_closure(F, bound, subsume=bound is None)[0] for F in pool[True])
    uns_ok = sum(resolve_closure(F, bound, subsume=bound is None)[0] for F in pool[False])
    print(f"   width {'unbounded' if bound is None else 'at most 3'}: satisfiable never refuted {sat_ok}/300, "
          f"unsatisfiable refuted {uns_ok}/300")

top = int(sys.argv[1]) if len(sys.argv) > 1 else 30
rng = random.Random(11)
print("\nunsatisfiable random 3-CNF, 4.5n clauses, width of derived clauses at most 3 (10 formulas per row)")
print(f"{'n':>4} {'refuted':>8} {'clauses held (median)':>22} {'n^3':>8} {'seconds':>8}")
for n in range(10, top + 1, 5):
    Fs = []
    while len(Fs) < 10:
        F = random_cnf(n, int(4.5 * n), 3, rng)
        if not dpll(F):
            Fs.append(F)
    t = time.time()
    res = [resolve_closure(F, 3) for F in Fs]
    print(f"{n:>4} {sum(r[0] for r in res):>5}/10 {sorted(r[1] for r in res)[5]:>22} {n ** 3:>8} {time.time() - t:>8.1f}",
          flush=True)
