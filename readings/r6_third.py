"""Readings for Proposition 8: a place of m advanced together with a quarter-turn of order 4.
Run: python3 readings/r6_third.py"""
from math import gcd

for m in (1, 2, 3):
    L = m * 4 // gcd(m, 4)
    alone = [k for k in range(1, L) if k % 4 == 0 and k % m != 0]
    third = [k for k in range(1, L) if L // gcd(L, k) == 3]
    pairs = len({(k % m, k % 4) for k in range(L)})
    print(f"place {m}: first return at {L:2}, visits {pairs:2} of {4 * m:2} pairs, "
          f"moves while the quarter is at rest at steps {alone or 'none'}, order-3 steps {third or 'none'}")
