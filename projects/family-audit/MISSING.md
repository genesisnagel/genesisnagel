# How much trust does a ranking put in the link screen?

A link permits two items to share a family. It never requires them to do so. A family must have **every** internal pair linked. A missing link may represent an oversight, so we ask how many additional permissions could change the result.

Consider this fictional input to [audit.py](audit.py).

```json
{"differences":[1,1,1,-1,"-1/2"], "edges":[[0,1],[1,2]]}
```

The raw lead is 3/10. With the listed links we can merge either adjacent pair of wins, leaving a lead of (1 + 1 − 1 − 1/2)/4 = **1/8**. No other nonsingleton family is allowed. If the screen missed just the pair (0,2), we can group all three wins together and obtain (1 − 1 − 1/2)/3 = **−1/6**. It takes one extra permission and two merges. Treating an entire connected component as a family would silently grant that permission.

## Exact threshold

For a partition P, let e(P) count absent pairs inside its families. Let M(P) be its mean of family means, positive for A. The minimum number of missing links needed to make an A victory uncertain is

```text
min { e(P)  over partitions P with M(P) ≤ 0 }.
```

For outright loss replace ≤ with <. An empty set gives infinity, reported as null. Every required absent pair must be added. Conversely, adding just those pairs permits P. Families are disjoint, so no pair is charged twice. This proves both directions. Below threshold **all** completions within budget preserve the stated guarantee. At threshold **some** completion defeats it.

## A lower bound without searching the enlarged graph

Suppose differences are in [−1,1] and the worst lead with no added links is L > 0. Any partition with m families giving a tie or loss requires

```text
e(P) ≥ mL / (1 − L)        for 0 < L < 1.
```

The inequality is strict for loss. If L = 1, every item is a win of magnitude one and reversal is impossible.

To see why, mark one endpoint of every absent internal pair. Split each distinct marked item off as a singleton, skipping items that are already alone. After t ≤ e(P) splits every remaining family is a clique in the original graph. When splitting a value v from a group of size s with remaining mean y, the **sum** of family means increases by

```text
v + y − (v + (s−1)y)/s = ((s−1)v + y)/s ≤ 1.
```

Thus (m+t)L ≤ m M(P) + t ≤ t, proving the bound. The proof also bounds the number of distinct items needed to cover the missing pairs. For equality take differences [1,1,−1] and no links. L = 1/3 and one extra link between the wins suffices for a tie with m = 2. If the raw lead is positive then a single family cannot defeat it, so m ≥ 2 is always safe in this bound.

## Why the computation is exact

On each remaining subset the algorithm fixes its first item and tries every possible family containing it, including families that require extra links. Each partition has exactly one such first family. Removing it leaves a smaller instance. The empty subset has zero families, missing pairs and score sum.

For each reachable pair (family count, missing pairs), keep the smallest and largest **sum** of family means and one partition attaining each. Adding a fixed first family adds the same count, cost and score to every continuation. It therefore suffices to keep these two extrema by induction. A common integer scale divisible by each score denominator times each possible family size makes block means exact. Divide by the final family count and scale to recover the reported mean.

The lower endpoint for a cell detects existence of a tie or worse, or of a strict loss. Building m families from n singletons needs exactly n − m pairwise merges. The summary minimizes added links first across all cells, then merges. It also minimizes merges first under the user’s link budget, breaking ties by added links. Each result includes a witness. The interval endpoints need not imply every intervening score is attainable.

The audit enumerates subsets and is limited to 12 items. Equal family weighting, the permitted graph and the choice of scores are assumptions. Missing pairs count permissions, not independent errors. One screening failure might hide many pairs. No bound here estimates how likely a grouping is, establishes actual duplication or corrects uncertainty in the scores themselves.
