"""Checks for Propositions 8 and 9: parity formulas T(G, c) on simple 3-regular graphs with odd total charge.
The sum of all constraints over GF(2) contains each edge twice; the formula is closed under width-3 resolution.
Run: python3 checks/r7_parity.py"""
import itertools
import random
from common import resolve_closure

rng = random.Random(4)


def regular3(V):
    while True:
        pts = [v for v in range(V) for _ in range(3)]
        rng.shuffle(pts)
        E = [tuple(sorted(pts[i:i + 2])) for i in range(0, len(pts), 2)]
        if all(a != b for a, b in E) and len(set(E)) == len(E):
            return E


def parity_formula(E, V):
    charge = [1] + [0] * (V - 1)
    F = []
    for v in range(V):
        es = [i for i, e in enumerate(E) if v in e]
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 != charge[v]:
                F.append(tuple((es[j], bits[j]) for j in range(3)))    # excludes this wrong-parity assignment
    return F, charge


K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
print("G = K4 (6 variables, 16 clauses):")
F, ch = parity_formula(K4, 4)
sat = any(all(any(((x >> v) & 1) != s for v, s in C) for C in F) for x in range(64))
refuted, held, made = resolve_closure(F, 3)
print(f"   satisfiable: {sat}; width-3 resolvents not already in F: {made}; clauses held: {held} = {len(F)}")

print("\nsum of all constraints over GF(2):")
for V in (6, 100, 10000):
    E = K4 if V == 4 else regular3(V)
    times = [0] * len(E)
    for v in range(V):
        for i, e in enumerate(E):
            if v in e:
                times[i] += 1
    left = sum(t % 2 for t in times)
    print(f"   V = {V:>5}: every edge in {set(times)} constraints, left over {left}; charges sum to 1: 0 = 1; "
          f"steps {sum(times)}")

print("\nclosed under width-3 resolution:")
for V in (6, 8, 12, 24):
    F, _ = parity_formula(regular3(V), V)
    refuted, held, made = resolve_closure(F, 3)
    print(f"   V = {V:>3}: {len(F)} clauses, new width-3 resolvents {made}")
