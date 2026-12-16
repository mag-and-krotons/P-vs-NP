"""Shared definitions. A literal is (v, s): variable v, sign s. The literal is true at x when x_v != s,
so (v, 0) is x_v and (v, 1) is not-x_v. A clause is a tuple of literals; a CNF formula is a list of clauses."""
import random


def value(F, x):
    """F(x) in {0, 1} for an assignment x given as an integer bit vector."""
    return int(all(any(((x >> v) & 1) != s for v, s in C) for C in F))


def count(F, n):
    """k = number of satisfying assignments (by enumeration; used only to label samples)."""
    return sum(value(F, x) for x in range(1 << n))


def random_cnf(n, m, w, rng):
    return [tuple((v, rng.randint(0, 1)) for v in rng.sample(range(n), w)) for _ in range(m)]


def balanced_sample(n, w, m_range, per_side, seed):
    """per_side satisfiable and per_side unsatisfiable random formulas, labelled by enumeration."""
    rng = random.Random(seed)
    pool = {True: [], False: []}
    while min(len(p) for p in pool.values()) < per_side:
        F = random_cnf(n, rng.randint(*m_range), w, rng)
        s = count(F, n) > 0
        if len(pool[s]) < per_side:
            pool[s].append(F)
    return pool


def subcube(C):
    """Q(C): the assignments falsifying clause C. Every literal of C is false: x_v = s for each (v, s).
    Returned as the partial assignment {v: s}; all other variables are free."""
    return {v: s for v, s in C}


def dpll(F, a=None):
    """Satisfiability by search, used only to label large samples."""
    a = dict(a or {})
    while True:
        unit = None
        for C in F:
            if any(v in a and a[v] != s for v, s in C):
                continue
            free = [(v, s) for v, s in C if v not in a]
            if not free:
                return False
            if len(free) == 1:
                unit = free[0]
                break
        if unit is None:
            break
        a[unit[0]] = 1 - unit[1]
    free = sorted({v for C in F for v, s in C if v not in a})
    if not free:
        return True
    v = free[0]
    return dpll(F, {**a, v: 0}) or dpll(F, {**a, v: 1})


def resolve_closure(F, bound=None, subsume=False):
    """Returns (refuted, clauses held, resolvents made). With subsume, a resolvent containing a held clause is not kept."""
    W = set(frozenset(C) for C in F)
    by = {}
    for w in W:
        for l in w:
            by.setdefault(l, set()).add(w)
    work, made = list(W), 0
    while work:
        a = work.pop()
        for v, s in a:
            for b in list(by.get((v, 1 - s), ())):
                if sum(1 for u, t in b if (u, 1 - t) in a) != 1:
                    continue
                r = frozenset(l for l in a | b if l[0] != v)
                if (bound is not None and len(r) > bound) or r in W:
                    continue
                if subsume and any(w <= r for w in W):
                    continue
                made += 1
                if not r:
                    return True, len(W), made
                W.add(r)
                work.append(r)
                for l in r:
                    by.setdefault(l, set()).add(r)
    return False, len(W), made
