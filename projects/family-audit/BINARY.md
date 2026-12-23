# The exact cost of overturning a binary lead

Suppose every item gives A either +1 (a win) or −1 (a loss) against B.
Let W count wins and L count losses, with W > L. Each family gets its
average difference, and all families have equal weight. A merge reduces
the number of families by one. A missing pair is a pair placed in the
same family despite lacking a candidate link. Allow **at most** b such
pairs in all families combined.

**Only the links between wins matter for whether B can win.** In particular,
even if every link touching a loss is unknown, reviewing those links cannot
settle a disputed strict reversal under these assumptions.

Let c(b) be the smallest number of blocks into which the W wins can be
partitioned with at most b missing pairs inside blocks. At b = 0 this is
the minimum number of cliques partitioning the winning vertices.

| Question | Exact answer |
| --- | --- |
| Can B win? | Yes exactly when c(b) < L |
| Can A lose its strict lead, including a tie? | Yes exactly when c(b) ≤ L |
| Fewest merges for a strict reversal, if possible | W − L + 1 |
| Fewest merges for a tie, if possible | W − L |

## Why

Write S for the **sum** of the family averages. Dividing by the positive
number of families preserves its sign. Split a loss from any nonsingleton
family of size k. If the remaining members have average x, the change in S is

    x − 1 − ((k − 1)x − 1)/k = (x + 1)/k − 1 ≤ 0.

This split cannot add missing pairs. Repeat until each loss stands alone.
Every remaining block now scores +1. Therefore the minimum S is c(b) − L,
attained by an optimal partition of the wins with all losses separate.

A partition with S < 0 can thus be refined to at most L − 1 winning blocks
and L singleton losses. It had at most 2L − 1 families to begin with, so it
required at least W − L + 1 merges. Conversely, split winning blocks until
there are exactly L − 1 of them. This preserves feasibility, attains the
bound and gives S = −1. For a tie use L winning blocks instead, applying
the same argument to S ≤ 0.

## Two costs attain their minima together

For L ≥ 2 the smallest missing-pair budget permitting a strict reversal is

    min  Σ [ |C|(|C| − 1)/2 − edges(C) ]
         C

over partitions of the wins into **exactly L − 1** blocks C. Here edges(C)
counts candidate links inside C. The refinement above never spends more
missing pairs, so an optimum in this formula simultaneously minimizes
merges. With L ≤ 1 a strict reversal is impossible at any budget.

For example, use five wins, three losses and candidate links only along
the five-win path 1–2–3–4–5. Three winning blocks are necessary with no
missing pairs, so A can tie but cannot lose. One missing pair suffices.
Take {1,2,3} and {4,5}, charging for {1,3}. Leave all losses separate.
The item margin +2/8 becomes a family margin −1/5 after three merges.

These statements concern signs with an upper budget. Refining a partition
can change its exact cost and its denominator. The proof does not optimize
the normalized margin at fixed cost. It also excludes item ties. For example,
two wins, one loss and a tie can reverse if the two wins and the tie form a
single family. Their average 2/3 cannot offset the loss.
