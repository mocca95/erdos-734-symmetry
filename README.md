# A square-root bound on automorphisms in Erdős problem 734

**Tony Montero Canete · 23 December 2026 · Partial result for external review**

[Read the five-page paper](output/pdf/symmetry.pdf) · [LaTeX source](symmetry.tex) · [Research log in Spanish](RESEARCH.md) · [Exact checks](check.py)

[Erdős problem 734](https://www.erdosproblems.com/734) asks for proper pairwise balanced designs on every sufficiently large number of points with at most a constant times the square root of that number of blocks of each size. Every unordered pair of points must belong to exactly one block.

**Theorem in this note.** For every fixed $C>0$ there is a constant $D(C)$ such that if a proper pairwise balanced design on $n$ points has at most $C\sqrt n$ blocks of each size, then its full automorphism group has at most $D(C)\sqrt n$ elements.

This strengthens the symmetry bound in [B. L. Koch, version 2, Supplement §8](https://doi.org/10.5281/zenodo.25134586) for $C\ge\sqrt{14}$. It rules out any sequence of candidate designs with group order divided by $\sqrt n$ tending to infinity. **The existence question remains open.** In particular, this condition alone cannot rule out designs with trivial automorphism group.

## Proof outline

1. Reproduce the preliminary incidence and symmetry estimates from Koch.
2. Count incident point–block pairs with nontrivial stabilizer. This controls the total point stabilizer size after truncation.
3. On most points, sum the trace variance over orbits and round the mean incidence counts to nearby integers. A group of order $h\sqrt n$ with $h\to\infty$ would then yield at least a constant times $h$ distinct block stabilizer orders, all comparable with $h$.
4. Follow a composition series to the first subgroup of index at least $h$. The simple factor crossed there would have many divisors in that range and a positive proportion of elements of order bounded by a fixed power of the logarithm of its order. Section 3 gives the contradiction using the classification of finite simple groups.

## Reproduction

Run from the repository root with Python 3.10 or later. No third-party Python packages are needed.

```sh
python3 check.py > actual.txt
diff -u checks.txt actual.txt
```

The expected transcript is [checks.txt](checks.txt). The program enumerates all 8,778 labelled proper designs of orders 3 through 7, tests the 39 isomorphism classes with their full groups, and tests three restricted affine planes with translation subgroups. It checks the trace and orbit identities, the stabilizer and rounding inequalities, and two negative controls. A separate experiment tests a binary support model discussed in the research log. These are finite checks. No machine search enters the proof, and the code does not certify the asymptotic argument or the classification theorem.

Run `make paper` with pdfLaTeX and the packages listed in [symmetry.tex](symmetry.tex) to regenerate the PDF. An existing PDF is included for readers without TeX.

## Review and disclosure

OpenAI Codex (GPT-6) carried out the mathematical exploration, writing and computations under Tony Montero Canete's direction. A separate GPT-6 agent reviewed the argument adversarially without the originating agent's assessment. Its comments and the changes made are recorded in [RESEARCH.md](RESEARCH.md). External mathematical review is pending. No claim of priority or human verification is made.
