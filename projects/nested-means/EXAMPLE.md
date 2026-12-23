# Does the last number matter?

Kamila Szewczyk's [*The nested means problem*](https://iczelia.net/blog/avg/) (13 August 2023) asks how to choose the group sizes for a fixed range and nesting depth. The final worked example describes the range 1 through 32 at depth three, reports the counts (2, 4, 25) and gives the value 3.466666667.

Those counts sum to **31**. Under the post's convention, they place 1 and 2 at the outer level, 3 through 6 at the middle level and 7 through 31 at the inner level. The inner average is 19. The middle average is (3 + 4 + 5 + 6 + 19)/5 = 37/5. The outer average is (1 + 2 + 37/5)/3 = 52/15, matching the displayed decimal to its stated precision.

Here are **all** the minimizing count vectors at depth d = 3, ignoring the order of siblings.

| Range | Counts c, outer to inner | Minimum |
| --- | --- | --- |
| 1 through 31 | (2, 4, 25) | 52/15 |
| 1 through 32 | (2, 4, 26) and (2, 5, 25) | 7/2 |

Adding 32 creates a tie. We can place it in the innermost group while leaving the earlier numbers in place, or move 7 out one level and average 8 through 32 inside.

## A short proof without a search program

By the [spine theorem](SPINE.md), every optimizer here has three levels, with the smallest numbers at the outside. Write c = (a, b, n − a − b), where a and b are positive and the last count is at least two. The middle mean has t = b + 1 children, counting the inner mean as one. Applying the averaging rule twice to the tail gives the following identity for the final value V.

    2(V − 1) = a + [b + (n − a − b − 1)/(b + 1)]/(a + 1)
             = a + [t − 2 + (n − a)/t]/(a + 1).

For both ranges (2, 4, n − 6) gives V ≤ 7/2. Hence any optimizer must have a < 5, since the bracket is positive. Rearranging the same bound gives

    t + (n − a)/t ≤ (5 − a)(a + 1) + 2 = 11 − (a − 2)².

If a differs from 2, the right side is at most 10. But n − a ≥ 27, so the left side is at least 2√27 > 10 by the arithmetic–geometric mean inequality. This forces a = 2.

Multiplying through by t now gives

    (t − 5)(t − 6) ≤ 32 − n.

For either n the only integer possibilities are 5 and 6. Every other integer makes the product at least 2. When n = 32 both give equality, hence V = 7/2. When n = 31 the two values are 52/15 and 125/36 respectively. The first wins by just 1/180.
