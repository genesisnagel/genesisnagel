# Exact minimization with at most two choices per level

Write m = n − 1 and H_d(m) = 2(F_d(n) − 1), where F is the smallest root mean under the height bound d. The [structural argument](SPINE.md) gives

    H_1(m) = m
    H_d(m) = min over 0 ≤ j ≤ m of j + H_(d−1)(m−j)/(j+1).

Here j is the number of small leaves attached directly at the root, followed by one child containing all remaining leaves. The zero option just leaves a level unused. For d ≥ m ≥ 1 we may use the full binary spine. Its scaled value is 2 − 2^(1−m), by iterating the j = 1 step starting at H_1(1) = 1. This is the only optimal count vector once unary levels are suppressed, by strictness for distinct leaves. A single leaf needs no averaging.

## Locate every optimal first choice

**Lemma.** At fixed d, the difference H_d(m+1) − H_d(m) lies in [0,1]. Removing the largest input cannot increase a mean since it cannot exceed that input. This proves the lower bound. For the upper bound reuse a minimizing j for m at m+1. The inner value goes up by at most one by induction, and is divided by j+1. The base case is immediate.

**Two-choice theorem.** For m > d ≥ 2, set y = H_(d−1)(m), r = floor(√y). Every optimal j is either r − 1 or r. Discard zero. No need to try the other integers.

To prove it write h = H_(d−1) and g(j) = j + h(m−j)/(j+1). For j < m the sign of g(j+1) − g(j) is the sign of

    (j+1)(j+2) − h(m−j) − (j+1)[h(m−j) − h(m−j−1)].

For j ≥ r this is at least (j+1)² − y > 0 by the lemma. For j ≤ r − 2 it is at most (j+2)² − 2 − y < 0, since h(m−j) ≥ y − j. Zero cannot be optimal when another level is useful, by [strict improvement](SPINE.md). Since 1 ≤ y ≤ m, the remaining positive candidates are feasible. The exact comparison must retain ties. At n = 32 the inner decision has two optimal answers.

This also gives a count-vector formula. Start with d capped at m. At each step compute the two costs using smaller depths, prepend every minimizing positive j to the optimal vectors for (m−j,d−1), and stop at the base cases. A final ordinary mean on m+1 inputs contributes the last count m+1. The code uses an integer square root of the integer part of y, which gives the exact floor of its square root.

## Skipping a long binary prefix

Let ℓ be the lesser of the capped d and the first height h such that C_h(3) ≥ m, with [C defined here](GROWTH.md). The latter grows doubly exponentially. Find ℓ by iterating the integer rule starting at x = 3, keeping a running sum of the exposed counts.

For every outer step while the remaining depth exceeds ℓ, the preceding height can achieve scaled mean at most 3 on all m+1 inputs and hence also on any shorter range. Thus r = 1. The only possible positive choice is 1, also forced when the binary spine has full height. With s = d − ℓ these s steps can be compressed exactly:

    F_d(n) = 2 + (F_ℓ(n−s) − 2) / 2^s.

The prefix consists of s ones. Expanding it may cost far more than specifying it. For n ≥ 2 the remaining height is O(1 + log log(n+2)). Each recursive state uses at most three smaller states, one to locate r and up to two to compare. The resulting evaluation uses O((1 + log(n+1))^(log₂ 3)) arithmetic operations including integer square roots, before enumerating ties. This counts exact operations, not bit complexity. A compact recipe avoids constructing the potentially enormous integer 2^s. Writing an expanded vector or printing every tied solution necessarily costs at least the output size.

## Inverse examples

For a ceiling of 5/2 the scaled threshold x is 3. After one step it is 4. For every even input x = 2a, T(2a) = a(a+1), twice the next triangular number obtained from a. Thus the subsequent half-thresholds are 2, 3, 6, 21, 231, 26796, …, the classical [iterated triangular numbers](https://oeis.org/A007501). The capacity also counts the leaves exposed in earlier steps.

For a rational threshold the inverse solver checks at most two candidates per step as proved in [GROWTH.md](GROWTH.md). The second is unnecessary when x ≤ 2 floor(x/2) + 1, because one step right already costs at least one unit. For 2 < x < 3, j = 1 therefore suffices and the distance from 2 doubles. The implementation skips all consecutive such steps by integer bit length. The two-choice forward and inverse rules solve different problems.
