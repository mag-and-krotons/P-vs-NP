"""Checks for Proposition 6: with two literals per clause, F is unsatisfiable exactly when some literal reaches its
negation and back: an implication cycle through both. Steps grow linearly.
Run: python3 checks/r5_two_literals.py"""
import random
from common import balanced_sample


def implication_cycle(F, n):
    nxt = [[] for _ in range(2 * n)]                    # literal (v, s) is node 2v + s
    for (a, sa), (b, sb) in F:
        nxt[2 * a + (1 - sa)].append(2 * b + sb)        # not-first implies second
        nxt[2 * b + (1 - sb)].append(2 * a + sa)        # not-second implies first
    # strongly connected components (Tarjan, iterative): x and not-x in one component
    index, low, comp, on, stack, steps = {}, {}, {}, set(), [], 0
    c = 0
    for root in range(2 * n):
        if root in index:
            continue
        work = [(root, 0)]
        while work:
            u, i = work.pop()
            if i == 0:
                index[u] = low[u] = len(index)
                stack.append(u)
                on.add(u)
            if i < len(nxt[u]):
                work.append((u, i + 1))
                w = nxt[u][i]
                steps += 1
                if w not in index:
                    work.append((w, 0))
                elif w in on:
                    low[u] = min(low[u], index[w])
                continue
            if low[u] == index[u]:
                while True:
                    w = stack.pop()
                    on.discard(w)
                    comp[w] = c
                    if w == u:
                        break
                c += 1
            if work:
                p = work[-1][0]
                low[p] = min(low[p], low[u])
    unsat = any(comp[2 * v] == comp[2 * v + 1] for v in range(n))
    return not unsat, steps


pool = balanced_sample(10, 2, (10, 60), 300, seed=12)
ok = sum(implication_cycle(F, 10)[0] == sat for sat, g in pool.items() for F in g)
print(f"10 variables, two literals per clause: implication cycles decide {ok}/600")
rng = random.Random(5)
print(f"{'n':>7} {'clauses':>8} {'steps':>9} {'steps / (n + clauses)':>22}")
for n in (1000, 10000, 100000):
    F = [tuple((v, rng.randint(0, 1)) for v in rng.sample(range(n), 2)) for _ in range(n)]
    _, st = implication_cycle(F, n)
    print(f"{n:>7} {n:>8} {st:>9} {st / (2 * n):>22.2f}")
