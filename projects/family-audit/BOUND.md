# How large a lead can disappear?

Suppose every item has a paired score difference in [−1, 1], positive for A. A family contributes its mean difference, and all families count equally. The family size cap **k** must hold for the true partition. A graph with missed links may understate it.

**A raw item lead above (k − 1)/(k + 1) guarantees a positive family lead.** This threshold is sharp even if the all-singleton analysis and the unique fewest-family analysis agree on A. Knowing the item count often permits a stronger statement.

## The exact finite threshold

For **n** items in **m** nonempty families, with integer sizes from 1 to k and m ≤ n ≤ km, define

```text
T(n,m,k) = min(n − m, km − n, (k − 1) floor(m/2)).
```

If the item sum exceeds T, A must win after family weighting. At T a tie is possible. Below T, even a strict family loss is possible. These are worst cases over all compatible sizes and scores, with no graph restrictions. For a known graph or known item scores the same upper bound is safe but may be loose.

If m is unknown, take the largest T over integers from ceil(n/k) through n. Divide by n to compare to the item mean. For example, n = 6 and k = 3 allow m = 2, 3, 4, 5, 6 with T = 0, 2, 2, 1, 0 respectively. A lead above 1/3 suffices here, even though the count-free threshold is 1/2.

### Upper bound

Write sᵢ for family sizes and xᵢ for family means. Suppose Σxᵢ ≤ 0. The item sum S satisfies

```text
S = Σxᵢ + Σ(sᵢ − 1)xᵢ  ≤ n − m
S = kΣxᵢ − Σ(k − sᵢ)xᵢ ≤ km − n.
```

For the third bound, let P be the sum of positive means. The negative means have total magnitude at least P. Since no magnitude exceeds one, each side needs at least ceil(P) families. Thus P ≤ floor(m/2). Positive means receive weight at most k, negative means at least one, so S ≤ (k − 1)P.

### Attainment, including odd m

Start with m singletons. Put +1 in h = floor(m/2) families, −1 in h families and 0 in the remaining family if present. Add the n − m extra items, copying their family's score. Fill positive families to capacity first, then the zero family if present, then negatives. The family sum stays zero. Each addition contributes +1, then 0, then −1 in those phases. This gives exactly T. When m is odd, the middle phase explains why the first two bounds alone can overstate the possible lead.

To achieve any sum from −n up to but excluding T, continuously interpolate every item score from this construction toward −1. The family sum immediately becomes negative. This argument allows real scores. The tie construction itself uses only −1, 0 and +1.

## Why checking both extremes can fail

The first two bounds meet at m = 2n/(k + 1). Their minimum is never greater than n(k − 1)/(k + 1). Equality is possible with one size-k positive family and one negative singleton.

For a stronger stress test, fix k ≥ 2. Use a graph of disjoint complete groups of k items each. Make q groups entirely −1 and kq − 1 groups entirely +1, choosing q large enough that kq − 1 > q. Assume any subset of a group may form a family and no cross-group family is allowed.

* With every item separate, A wins.
* With the fewest possible families, each whole group is one family. All have equal size, so A wins by exactly the same mean.
* Collapse just the positive groups and leave negative items separate. The family sum is (kq − 1) − kq = −1. B wins.

The raw mean is ((k − 1)q − 1)/((k + 1)q − 1), approaching the universal threshold from below. For k = 2 and q = 2, just three positive pairs and two negative pairs suffice. The raw lead is 1/5, but the intermediate partition gives −1/7.

This is a sensitivity result. The construction establishes the existence of a compatible partition. It supplies no probability that the partition is correct, and no evidence of bias in any particular benchmark. The proof uses elementary bounded weighting and a greedy allocation argument. It does not establish historical priority.
