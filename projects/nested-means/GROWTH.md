# Why two is a critical average

How long an initial segment of the positive integers fits under a given mean? There is a sharp transition. **Below 2 the length stays bounded. At 2 it grows linearly with depth. Above 2 it grows doubly exponentially.** Even the exponent governing the third regime has a surprise. It is continuous but has corners on a dense set.

## Capacity and a one-step rule

Use [the spine recurrence](SPINE.md) with height at most d ≥ 1. Write n = m + 1. For a raw mean limit M ≥ 1 set x = 2(M − 1). Define

    H_d(m) = 2(F_d(m+1) − 1)
    C_d(x) = largest m with H_d(m) ≤ x.

The largest feasible **number of leaves** is C_d(x) + 1. Feasibility is downward closed in m. Remove the largest leaf from an optimal tree, suppressing a unary vertex if necessary. This cannot increase the value or height.

Let fⱼ(x) = (x − j)(j + 1). The first-level choice j is feasible exactly when the remaining index m − j can fit under fⱼ(x). This proves finiteness by induction and gives, for real x ≥ 0,

    C_1(x) = floor(x)
    C_d(x) = max over integers 0 ≤ j ≤ x of j + C_(d−1)(fⱼ(x)).

These functions are nondecreasing and satisfy C_d(y + 1) ≥ C_d(y) + 1. The base case is immediate. Reuse a maximizing j for y at y + 1. The inner argument increases by j + 1, so the induction hypothesis applies.

Put b = floor(x/2) and T(x) = f_b(x). The quadratic in j is maximized by b, with a possible tie at b − 1. No j < b improves the capacity, since it has both a smaller initial contribution and no larger inner argument. Moving t steps right costs

    f_b(x) − f_(b+t)(x) = t(t + 2b + 1 − x).

For integer x this is at least t for every integer t ≥ 1. Hence the inner capacity falls by at least t whenever the shifted choice is feasible. This proves the exact integer rule

    C_d(x) = floor(x/2) + C_(d−1)(floor((x+1)²/4))     (d ≥ 2).

For real x the same comparison excludes any improvement for t ≥ 2. Thus testing b and b + 1, when feasible, suffices. **Rounding the threshold first can fail.** At x = 3.9 and d = 2, b = 1 yields 6 while j = 2 yields 7. The integer threshold 3 gives only 5.

## A sharp real-threshold estimate

Set u₀ = x, uᵢ₊₁ = T(uᵢ) and define

    B_d(x) = floor(u_(d−1)) + sum from i = 0 to d − 2 of floor(uᵢ/2).

Then

    B_d(x) ≤ C_d(x) ≤ B_d(x) + d − 1.

Always taking b gives the lower bound. Along an optimal path chosen by the two-candidate rule, each successive threshold is at most the corresponding uᵢ because T is nondecreasing and dominates every fⱼ. The selected j is thus at most floor(uᵢ/2) + 1. At the last step use C_1. Summing proves the upper bound. Integers give equality on the left. Thresholds just below 2 attain the right endpoint, as shown below.

For **fixed d**, let h = 2^(d−1). Since T(x) is asymptotic to x²/4 at infinity, iteration and the estimate give

    C_d(x) ∼ 4 (x/4)^h          as x → ∞
    H_d(m) ∼ 4 (m/4)^(1/h)     as m → ∞.

For the second line, take the proposed right side multiplied by 1 − ε and 1 + ε, for fixed 0 < ε < 1. Their capacities divided by m tend to (1 − ε)^h and (1 + ε)^h respectively, bracketing m. Send ε to zero. These are fixed-depth limits. They need not be uniform in d.

## Fixed threshold, growing depth

### Below 2 in the original scale

For 0 ≤ x < 2 define K(x) = floor(log₂(2/(2 − x))). Then

    C_d(x) = min(d, K(x)).

For x < 1 only j = 0 is available. For 1 ≤ x < 2, either j = 0 preserves x or j = 1 sends it to 2x − 2 and reduces K by exactly one. The formula follows by induction starting with C_1(x) = floor(x). For x just below 2 with K ≥ d, every uᵢ equals x because b = 0. Then B_d(x) = 1 and C_d(x) = d, proving sharpness of the preceding estimate.

### Exactly 2

At x = 2 the integer rule gives T(2) = 2 and C_d(2) = 1 + C_(d−1)(2). Thus C_d(2) = d + 1 and **the largest n is d + 2**.

### Above 2

For x > 2, uᵢ ≥ 2 + 2ⁱ(x − 2), since T(v) ≥ 2(v − 1) for v ≥ 2. In fact the eventual growth is much faster. With log denoting the natural logarithm, set

    L(x) = lim as k → ∞ of 2^(−k) log(uₖ/4).

For every v ≥ 2 the quadratic maximum gives

    v²/4 ≤ T(v) ≤ (v+1)²/4,       T(v) + 4 ≤ (v+4)²/4.

Consequently the left and right expressions below are respectively nondecreasing and nonincreasing in k, and their difference is at most 2^(−k) log 3.

    2^(−k) log(uₖ/4) ≤ L(x) ≤ 2^(−k) log((uₖ+4)/4).

This proves existence and supplies a certified enclosure. The convergence is uniform on [2,∞). As T is continuous, L is continuous. L(2) = 0 while L(x) > 0 for x > 2, since eventually uₖ > 4. Shifting the index gives L(T(x)) = 2L(x).

Exponentiating the bounds shows that 4 exp(2ᵏ L(x)) lies between uₖ and uₖ + 4. The earlier terms in B_d are negligible compared with u_(d−1), since their sum is at most d times u_(d−2) and u_(d−1) ≥ u_(d−2)²/4. Thus for each fixed x > 2,

    C_d(x) ∼ 4 exp(2^(d−1) L(x))      as d → ∞.

For example, a raw mean limit of 5/2 means x = 3. The first six capacities are 3, 5, 9, 18, 54 and 495. At fixed M > 2 the least sufficient depth for n leaves is log₂ log n + O(1), with a constant depending on M.

## Dense corners in the growth exponent

**Theorem.** For x > 2, L has positive left and right derivatives. They differ precisely when T iterated zero or more times at x reaches an even integer. The right derivative is then strictly larger. The exceptional set is countable and dense. At 2 there is no right derivative.

### One-sided products

Let j₊(v) = floor(v/2) and j₋(v) = ceil(v/2) − 1. They select the linear pieces of T immediately to the right and left of v. Write

    Rₖ(x) = 2^(−k) log(uₖ/4)
    q±(v) = v / (2(v − j±(v))).

Since T is increasing, the one-sided chain rule gives

    Rₖ′±(x) = (1/x) product from i = 0 to k − 1 of q±(uᵢ).

Indeed, the new factor is v T′±(v)/(2 T(v)). Each q is between v/(v+2) and 1. On every compact interval [s,t] with s > 2, the tail sum of 1 − q±(uᵢ) is uniformly bounded by the corresponding tail of

    sum over i ≥ 0 of 2 / (2 + 2ⁱ(s − 2)).

Hence the finite products converge uniformly to positive products. To justify passage to derivatives even at corners, take l > k. The slopes of Rₗ − Rₖ are uniformly bounded in absolute value by the tail bound starting at k divided by s. On this interval there are only finitely many breakpoints for these two functions. Applying the mean value theorem on each smooth piece gives the same bound for all difference quotients across them. Let l tend to infinity. The quotients of L and Rₖ therefore differ by a bound tending to zero with k. Taking one-sided limits at interior points proves that L has the displayed infinite products as its one-sided derivatives.

The factors agree unless v is even, when q₊(v) > q₋(v). A strict inequality in even one factor persists in the positive products. Each iterate of T is strictly increasing on (2,∞), so the set of points hitting even integers is countable. Every open subinterval there expands by a factor at least two at each step, hence some image contains an even integer. This proves density.

### What happens at the transition?

For 0 ≤ z ≤ 2, T(2 + z) = 2 + 2z. Thus L(2 + z)/z for z > 0 stays unchanged when z is repeatedly halved in that range. If a right derivative existed at 2, all those ratios would equal that derivative. Then L would be linear on (2,4), contradicting the dense corners just proved. In particular the rate at which the exponent turns on depends on how the threshold approaches 2.
