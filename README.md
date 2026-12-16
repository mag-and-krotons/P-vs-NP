# P and NP as inverse readings

**Abhijit Singh** · ORCID [0009-0002-7161-1805](https://orcid.org/0009-0002-7161-1805) · 16 December 2026

Paper: [`paper/p-vs-np.pdf`](paper/p-vs-np.pdf) (source: [`paper/p-vs-np.tex`](paper/p-vs-np.tex))

## The structure

A closed lap of three turns of π each. One lap reverses a reading, and two laps return it.
The half-lap, at π/2, stands exactly between a reading and its reverse.

## The resolution

> **P is the inverse of NP, and NP is the inverse of P.**

A formula F and its negation ¬F are one reading, and the same reading after one half-turn.
- In their 0/1 form they sum to the identity: F + ¬F = 1.
- In their ±1 form they cancel: f + (−f) = 0.
- At π/2 each holds half.

The answer to "is F satisfiable?" is written in F itself. Each clause C writes its falsifying subcube Q(C),
symbol by symbol, and F is unsatisfiable exactly when those subcubes cover {0,1}ⁿ. Both sides of the
question are statements about that one family:
- A certificate (the NP reading) is a point the family leaves uncovered.
- The absence of a certificate (the deterministic reading) is the covering.

They are one object, read from inverse sides.

## The deductions

Each statement is deduced from the ones before it. Read in order, they compile into the resolution.

| # | Statement |
|---|---|
| Lemma 1 | One lap of three half-turns reverses a reading; two laps return it. |
| Lemma 2 | The half-lap H = ((1+i)/2)I + ((1−i)/2)T satisfies H² = T and H⁴ = I. It fixes the shared part (M+Mᵀ)/2 and turns the opposed part (M−Mᵀ)/2 by i. |
| Lemma 3 | ¬F is F after one half-turn: F + ¬F = 1, F ∧ ¬F = 0, f + (−f) = 0. |
| Lemma 4 | With every variable at its midpoint, d(F) + d(¬F) = 1, and F is unsatisfiable exactly when d(F) = 0. |
| Proposition 5 | {x : ¬F(x) = 1} = ⋃ Q(C). So F is unsatisfiable exactly when the subcubes written by F cover the cube. |
| Corollary 6 | A certificate and the covering are statements about one family, and each is the negation of the other. |
| Proposition 7 | Combining two clauses that clash at exactly one variable (resolution) cancels that variable and never changes the covering. Carried through, it reaches the empty clause exactly when F is unsatisfiable. |
| Proposition 8 | With two literals per clause, F is unsatisfiable exactly when a literal leads to its negation and back: a closed lap. This takes linear steps. |
| Proposition 9 | A place of three is the first place that a quarter-turn does not carry along: the third starts the movement. |
| Proposition 10 | Parity formulas: each edge is read twice and returns, giving 0 = 1. This takes linear steps. |
| Proposition 11 | Parity formulas are closed under width-3 resolution: a fixed point, complete as written. |

## Readings

Each statement comes with a computation. Run any file from `readings/` with Python 3; nothing outside the
standard library is needed. Each output is saved next to its script as a `.txt` file.

| File | Accompanies |
|---|---|
| `r1_lap.py` | Lemmas 1, 2 |
| `r2_density.py` | Lemmas 3, 4 |
| `r3_covering.py` | Proposition 5 |
| `r4_resolution.py [n]` | Proposition 7. Width-3 resolution on unsatisfiable random 3-CNF up to n variables (default 30; the saved run goes to 45) |
| `r5_two_literals.py` | Proposition 8 |
| `r6_third.py` | Proposition 9 |
| `r7_parity.py` | Propositions 10, 11 |

## Building the paper

```bash
cd paper && pdflatex p-vs-np.tex && pdflatex p-vs-np.tex
```
