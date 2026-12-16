"""Checks for Proposition 7: the step (1, 1) in Z_m x Z_4.  Run: python3 checks/r6_third.py"""
from math import gcd

for m in (1, 2, 3):
    L = m * 4 // gcd(m, 4)
    alone = [k for k in range(1, L) if k % 4 == 0 and k % m != 0]
    third = [k for k in range(1, L) if L // gcd(L, k) == 3]
    pairs = len({(k % m, k % 4) for k in range(L)})
    print(f"m = {m}: order {L:2}, visits {pairs:2} of {4 * m:2} elements, "
          f"first coordinate nonzero while second is zero at k = {alone or 'none'}, elements of order 3 at k = {third or 'none'}")
