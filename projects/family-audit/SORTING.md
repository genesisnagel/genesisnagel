# One sequence of merges gives every worst case

Consider n paired scores dᵢ, positive for A. Each item has exactly one type. A family can be **any nonempty subset of one type**. Every item belongs to exactly one family. A partition's margin is the arithmetic mean of its family means.

**Claim.** There exists one nested sequence of merges that minimizes the margin at every feasible family count. A second sequence maximizes it. Both sequences and all the bounds can be computed in O(n log n) comparisons and arithmetic operations and O(n) storage. The unrestricted case uses one type. The method does not enumerate partitions.

This is useful because an auditor may know neither how many groups are justified nor how to form them. The same computation answers both questions of sensitivity. It gives the worst result at each count and an explicit way to realize it.

## 1. Inside one type

Begin with singletons. Spending j merges reduces the number of families by j. For now minimize the **sum** of family means, since the denominator at fixed count is constant.

In a family of size r, an item's coefficient in this sum falls from 1 to 1/r. Call the removed weight w. The whole family removes r − 1 units of weight, so the type removes exactly j. No family can have more than j + 1 members. Hence

    0 ≤ wᵢ ≤ j/(j+1)    and    Σ wᵢ = j.

To maximize the removed score Σ wᵢ dᵢ subject only to these constraints, fill the j + 1 highest scores to the cap. Transferring available weight from a lower to a higher score never hurts. This linear relaxation is exact. Put those j + 1 items together and leave the rest separate. For j = 0 do nothing. Negative scores and ties cause no problem.

## 2. Across types

Within each type sort scores x₁ ≥ x₂ ≥ … and write aₛ for the mean of the first s. Growing the top block from size s to s + 1 removes this much more from the sum of family means:

    gₛ = aₛ + xₛ₊₁ − aₛ₊₁ = (aₛ + s xₛ₊₁)/(s+1).

These gains are nonincreasing. Both aₛ and xₛ₊₁ decrease weakly, and the next weighted average puts more weight on the smaller term.

Now sort all such gains from all types together in descending order, preserving the original order on ties. The first j entries respect all within-type prerequisites. No other allocation of j merges can remove a larger sum, since it too can be optimized within each type and must then use j entries from this same list. This proves optimality **simultaneously** for every j. Even a negative gain must be taken if the specified count requires it.

Let S be the raw sum. After j merges the minimum is

    Lⱼ = (S − sum of first j gains)/(n − j).

Negate the input and then negate each lower bound to get the upper bound. The two sequences generally differ.

## 3. The most damaging count can be in the middle

With g the next gain, the change in the lower bound is (Lⱼ − g)/(n − j − 1). Once it becomes nonnegative, the lower bound cannot fall again, since gains never increase. So the counts permitting a strict loss form one contiguous interval, possibly empty. This does not imply that every margin between the endpoints at a fixed count is attainable.

For five types of two identical items each, use three types scoring +1 and two scoring −1. The raw and fully grouped margins are both +1/5. The worst margin is −1/7 after just the three positive merges. See [the sharp general construction](BOUND.md).

## Scope and cost

Sorting within types and sorting at most n − 1 gains dominate. Store a merge as two item indices, the anchor of the block and the new singleton. Printing a fresh partition for every count could cost quadratic space. Rational arithmetic costs depend on operand lengths. The type list is the input, without building a dense graph.

A size cap, a mandatory pair, overlapping permissions or a budget for omitted links can invalidate the proof. For example, the [path example](MATCHING.md) has incompatible optimal one- and two-merge choices. For small general graphs use [the exact subset algorithm](MISSING.md).

## Relation to prior work

[The nested means problem](https://iczelia.net/blog/avg/) explores leaving small integers separate in a single list. [Federgruen and Groenevelt](https://business.columbia.edu/faculty/research/greedy-procedure-resource-allocation-problems-necessary-and-sufficient-conditions) study greedy resource allocation under diminishing returns. We use those familiar ideas. The argument here identifies the exact removed-weight constraint, proves its attainment for arbitrary signed scores, derives the type-specific gains and supplies two compact sequences certifying every count. We have not established priority for this result.
