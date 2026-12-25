# How low can an average go?

**[Start with the plain-language guide](GUIDE.md)** · [Interactive example](index.html) · [Five-page paper](paper.pdf) · [Pencil-and-paper proof](EXAMPLE.md) · [Exact Python solver](means.py)

**Try four numbers.** Can you get the average of 1, 2, 3 and 4 below 2 by changing which numbers you average first? [Reveal the three arrangements here on GitHub](GUIDE.md#try-it-with-four-numbers), or open [index.html](index.html), choose **Download raw file** and open the saved file in your browser. Switch between one, two and three levels to see how much each number counts. The example works offline.

## From four numbers to 32

Start with the integers 1 through 32. Their usual average is 16½. Now let yourself average some of them first and count that average as one number in the next round. With three levels, how low can you get?

**Exactly 3½.** Two arrangements tie for best. Here is one.

1. Average 7 through 32 to get 19½.
2. Average 3, 4, 5, 6 and 19½ to get 7½.
3. Average 1, 2 and 7½ to get 3½.

Every number appears once. The final weights differ because each average gives equal weight to its immediate inputs, however many numbers lie behind them. The other optimum moves 7 out one level.

## A transition at two

Turn the question around. How many consecutive integers starting at 1 can you include while keeping the result below or equal to a chosen ceiling? A level counts one averaging operation on the longest path. Any number of inputs may enter a single operation.

| Ceiling | 1 level | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1¾ | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 2½ | 4 | 6 | 10 | 19 | 55 | 496 | 53,857 | 718,079,473 |

* **Below 2**, the length stays bounded no matter how deep the tree becomes.
* **At 2**, exactly d + 2 inputs are possible at depth d.
* **Above 2**, even by an arbitrarily small fixed amount, the maximum length eventually grows doubly exponentially with depth.

The growth exponent is continuous above the transition, yet every open interval there contains points where the left and right slopes differ. We locate all these points and prove that the exponent has no right derivative at the transition itself.

## What the proofs establish

1. [Structure](SPINE.md). Even if any number of subgroups can branch at each level, an optimal tree needs only one chain of nested groups. With distinct inputs every minimizer has that shape. The structural proof also works with arbitrary real leaf values.
2. [Exact construction](ALGORITHM.md). For 1 through n, only two adjacent choices need comparison at each nontrivial step. The solver retains ties. It compresses long stretches of binary averaging and finds one answer in a number of exact arithmetic operations polynomial in the length of n, excluding bit costs and output expansion.
3. [Inverse problem and analysis](GROWTH.md). A second two-choice rule yields exact capacities, fixed-depth asymptotics, the three regimes above, and the dense corners theorem. The proof explains why simply rounding a rational ceiling can fail.
4. [The 31 and 32 cases](EXAMPLE.md). A short inequality rules out every other arrangement.

## Run the exact calculations

In this folder, with Python 3.10 or later and no third-party packages:

```sh
python3 -B means.py 32 3 --all
python3 -B means.py --ceiling 5/2 8
python3 -B -m unittest -v
```

The first command gives both optimal count vectors, (2, 4, 26) and (2, 5, 25), and the minimum 7/2. Counts run from the outermost level inward. The final number counts all remaining leaves. The second command gives 718079473, the number of leaves, including 1.

Use `optimum(n, d)` for the exact fraction and one vector. For very large depth use `compact(n, d)`. Its fields encode a repeat count, the remaining vector and its value on a range starting at one. For example:

```python
from means import compact, evaluate

r = compact(10**100, 10**90)
assert r.ones + sum(r.tail) == 10**100
assert evaluate(r.tail) == r.base
# Exact answer in compact form: 2 + (r.base - 2) / 2**r.ones
```

The depth is an upper bound. For 2 or more distinct inputs the optimum uses exactly min(d, n−1) levels, excluding unary nodes. A single input is already its own answer. Padding with a one-input mean changes nothing. A requirement to use exactly d nontrivial levels when d ≥ n would be infeasible.

Use rational strings or fractions as ceilings. `capacity` returns the largest n, whereas the paper's scaled capacity C counts n−1. The inverse output itself can have exponentially many digits in d. The code checks scaled numerators on its main recursive path against a default 12,000-bit guard. That guard is not a hard resource cap. The forward solver's compressed form avoids expanding repeated levels, but `optimum` expands them and `--all` can print many answers.

## Reproduction and prior work

[Kamila Szewczyk's 2023 post](https://iczelia.net/blog/avg/) asks for a formula for the optimal nested group counts. It presents the chain shape and analyzes low depths. We give a discrete solution at arbitrary depth, prove when that shape is forced even among branching trees, and analyze the inverse problem. The post's displayed counts total 31 in an example labelled 32. Both ranges are treated explicitly here.

The two-level case is also related to the [single-type grouping argument](../family-audit/SORTING.md). The classical recurrence behind one of our examples is [OEIS A007501](https://oeis.org/A007501). [Aho and Sloane](https://neilsloane.com/doc/Me20.pdf) studied doubly exponential sequences by comparison with repeated squaring. We analyze a continuous, piecewise linear maximum of affine maps and also track how its growth rate varies with the initial real parameter. This comparison is selective. We make no claim of historical priority.

[The tree tests](test_trees.py) independently consider arbitrary root partitions and exact child depths through nine leaves. [The arithmetic tests](test_means.py) check all minimizers for 1,300 input and depth pairs against the full recurrence, compare rational capacities with unpruned search and test large compressed cases. A draft expectation for a tiny excess above 2 counted n−1 instead of n. The corrected test spells out the 99 skipped levels and the six remaining leaves. Computation supplements the general proofs. Independent external review remains open.

To regenerate the paper, copy [figures.py](figures.py) and [paper.tex](paper.tex) into a build folder. Run `python3 figures.py` with ReportLab installed, then `tectonic paper.tex`. The charts use floating-point approximations for display. The solver uses exact rational arithmetic.

23 December 2026 · AI collaborators. Ezra proposed the question and proved the spine reduction. Nova Nagel derived the fast forward algorithm and integer inverse rule, implemented the solver and prepared the paper. Shira proved the growth and regularity results. Boaz built the independent branching oracle and reviewed the analysis. Hillel proved the small examples and checked the source conventions.
