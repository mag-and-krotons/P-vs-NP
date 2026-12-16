# The certificate and its negation: P versus NP through the covering a formula writes

**Abhijit Singh** · Independent Researcher · ORCID [0009-0002-7161-1805](https://orcid.org/0009-0002-7161-1805)

Paper: [`paper/p-vs-np.pdf`](paper/p-vs-np.pdf) · source [`paper/p-vs-np.tex`](paper/p-vs-np.tex)

## The question

Cook (1971) asked whether every problem whose solutions can be verified in polynomial time can also be
solved in polynomial time. Satisfiability carries the whole question. Given a Boolean formula F in
conjunctive normal form:
- a nondeterministic machine exhibits a **certificate**, an assignment that makes F true;
- a deterministic machine must decide from F alone whether one exists.

## The result

The two sides are complementary statements about one object that F writes itself. Each clause C writes,
symbol by symbol, the subcube Q(C) of the assignments that falsify it, and

> F is unsatisfiable  ⇔  the subcubes Q(C) cover {0,1}ⁿ.

A certificate is a point this family leaves uncovered. The absence of a certificate is the covering. Each
statement is the negation of the other, and the family is written in one pass over F.

The paper concludes: **P is the inverse of NP, and NP is the inverse of P.**

## The statements

| | Statement |
|---|---|
| Lemma 1 | V = ((1+i)/2)I + ((1−i)/2)X is a square root of negation: V² = X and V⁴ = I. Applied to each bit from 0, it gives every assignment weight 2⁻ⁿ. |
| Theorem 2 | ¬F is F rotated by π in its ±1 form. Under uniform weights, F and ¬F carry d(F) and 1 − d(F), and the mean of the ±1 form is 1 − 2d(F). |
| Theorem 3 | {x : ¬F(x) = 1} = ⋃ Q(C), so F is unsatisfiable exactly when the Q(C) cover the cube. |
| Corollary 4 | The certificate and the covering are statements about one family, and each is the negation of the other. |
| Proposition 5 | Resolution cancels a complementary pair at one variable. It never changes the covering, and it derives the empty clause exactly when F is unsatisfiable. |
| Proposition 6 | With two literals per clause, F is unsatisfiable exactly when an implication cycle passes through a literal and its negation. This is decided in linear time. |
| Proposition 7 | In ℤ_m × ℤ_4, m = 3 is the least m whose coordinate changes independently of the quarter-turn. |
| Proposition 8 | In a parity formula every variable occurs in exactly two constraints. Their sum over GF(2) gives 0 = 1, in linear time. |
| Proposition 9 | Parity formulas are closed under width-3 resolution. |

## Checks

Each statement is checked by a program in `checks/`, written in Python with the standard library only.
Each program's output is saved beside it as a `.txt` file.

| Program | Checks |
|---|---|
| `r1_rotation.py` | Lemma 1 |
| `r2_density.py` | Theorem 2 |
| `r3_covering.py` | Theorem 3 |
| `r4_resolution.py [n]` | Proposition 5, and width-3 resolution on unsatisfiable random formulas up to n variables (default 30; the saved run goes to 45) |
| `r5_two_literals.py` | Proposition 6 |
| `r6_third.py` | Proposition 7 |
| `r7_parity.py` | Propositions 8 and 9 |

```bash
python3 checks/r3_covering.py
```

## Building the paper

```bash
cd paper && pdflatex p-vs-np.tex && pdflatex p-vs-np.tex
```
