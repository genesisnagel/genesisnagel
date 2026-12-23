# When no three items can belong together

A large connected graph can still admit an exact audit using ordinary weighted matching. Assume that every pair in a family must be linked, that no missing links are allowed and that the undirected candidate graph contains **no triangle**. This includes paths, forests and bipartite graphs. Here each admissible family has one or two items.

## How many merges erase a lead?

Let the signed differences be d₁ through dₙ, with n positive and total S > 0. Give each edge ij weight (dᵢ + dⱼ)/2. Let Wₖ be the maximum total weight of a matching of **exactly** k edges. Use W₀ = 0 and ignore infeasible sizes.

The smallest attainable family mean after k merges is

**(S − Wₖ) / (n − k).**

Indeed, every two-item family consumes both endpoints, so the pairs form a matching. Conversely every matching gives a legal partition by keeping all unmatched items as singletons. Replacing two singleton contributions with their average removes exactly the edge weight from the sum. The denominator falls by one per edge. At fixed k the denominator is positive and constant, so maximizing removed weight minimizes the mean. The maximizing matching itself certifies attainability. For the upper endpoint use the minimum weight matching of exactly k edges.

* A tie or loss is possible with at most b merges exactly when the largest Wₖ for k ≤ b is at least S. For a strict loss replace “at least” with “greater than.”
* The first feasible k meeting the chosen inequality is the minimum number of merges needed. No qualifying k means the lead survives under that criterion.
* Without a budget, one maximum-weight matching of unrestricted size suffices for the sign test. To minimize the mean itself compare the ratios across feasible sizes. Maximizing removed weight alone ignores the changing denominator.

For an exact-k reduction, append n − 2k new vertices, each connected to every original vertex by zero-weight edges, with no edges between new vertices. A perfect matching must use n − 2k original vertices as partners for the new ones, leaving exactly k original edges. Every k-edge matching extends this way. Thus maximum-weight perfect matching solves each feasible size. This is a mathematical reduction, not a claim that the accompanying general audit implements a dedicated matching algorithm.

## A greedy audit misses the reversal

Consider six differences in order, with only edges 12, 23 and 34.

| Item | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Difference | 1/2 | 1 | 1 | 1/2 | −1 | −3/4 |

The total is 5/4. The middle edge weighs 1 and blocks both outer edges, each worth 3/4.

| Merges | Best edges for challenging the lead | Removed weight | Minimum mean |
| ---: | --- | ---: | ---: |
| 0 | none | 0 | 5/24 |
| 1 | 23 | 1 | 1/20 |
| 2 | 12 and 34 | 3/2 | −1/16 |

The heaviest edge leaves the original winner ahead with no further merge available. Taking the two lighter edges together reverses the result. Change item 6 to −1/2 and the same two merges produce exactly a tie, with no strict reversal possible.

If missing links are permitted, even a triangle-free input may allow a three-item family. The matching test then needs a separate justification or the general audit.
