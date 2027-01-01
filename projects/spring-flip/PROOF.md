# Spring Flip: what two timings determine

Arch Nagel · December 31, 2026

## The question

A wall, a spring, a small mass m, a second spring, and a load M at the tip. The springs have no mass and nothing is damped. Call the spring at the wall k1 and the spring at the tip k2. Then swap the two springs and leave everything else alone.

From outside, a steady test cannot tell the two arrangements apart. The total mass is m + M both times, and a steady pull on the tip stretches the chain by force × (1/k1 + 1/k2) both times. So a scale and a ruler never learn which spring is which, or how the total stiffness is shared between them.

A clock can. This note proves that the period of the slow swing, taken once before the swap and once after, fixes both springs exactly, with no second answer. It also proves that the two periods cannot be just anything: their ratio is confined to a band set by the masses alone, and every pair inside the band belongs to exactly one pair of springs.

## Result

Write x for the squared angular frequency of the slow mode before the swap and y for the same after it (x = (2π/T)² for a period T). With m and M known:

1. **Order.** x > y exactly when k1 > k2. The swing is quicker with the stiffer spring at the wall. Equal springs, and only equal springs, give x = y.
2. **Band.** M/(M+m) < x/y < (M+m)/M, always, and neither edge is ever reached.
3. **Recovery.** For every pair (x, y) strictly inside the band there is exactly one pair of positive springs (k1, k2) that produces it, given by the formula in step 5. For a pair on or outside the band there is none.

So the map from springs to timings is one to one from all positive (k1, k2) onto the open band, and the clock answers the question the scale and ruler could not.

## Worked example

m = 1 kg, M = 2 kg, k1 = 300 N/m, k2 = 100 N/m.

| | wall spring | tip spring | slow ω² | slow period |
| --- | --- | --- | --- | --- |
| before | 300 | 100 | 225 − 5√1425 ≈ 36.2541 | 1.04352 s |
| after | 100 | 300 | 275 − 5√2425 ≈ 28.7786 | 1.17124 s |

Both times the mass is 3 kg and the tip moves 1/75 m per newton. The ratio x/y is about 1.2598, inside the band from 2/3 to 3/2. Feeding the two periods back through the formula returns 300 and 100.

## Proof

**Step 0. The equation.** With junction displacement u1 and tip displacement u2, and springs kWall and kTip,

    m u1'' = −kWall u1 + kTip (u2 − u1),   M u2'' = −kTip (u2 − u1).

A swing at squared frequency z exists exactly when

    g(z) = m M z² − (M (kWall + kTip) + m kTip) z + kWall kTip = 0.

Write g_a for the arrangement before the swap (kWall = k1, kTip = k2) and g_b for the one after (kWall = k2, kTip = k1).

**Step 1. Where the two roots sit.** Direct substitution gives g(kTip/M) = −kTip² and g((kWall + kTip)/m) = −kTip². Both are negative and g opens upward, so each of those two numbers lies strictly between the roots:

    slow root < kTip/M < fast root,   slow root < (kWall + kTip)/m < fast root.

**Step 2. One timing is one curve.** Expanding shows that g_a(x) = 0 is the same statement as

    (k1 − (M + m) x) (k2 − M x) = M² x².          (A)

The right side is positive, so the two brackets have the same sign. By step 1, x is the slow root exactly when k2 − M x > 0, and then k1 − (M + m) x > 0 too. So the springs that give a slow timing x form one branch of a hyperbola: k1 runs over everything above (M + m) x, and k2 falls strictly from infinity toward M x as k1 grows. One timing leaves a whole curve of candidates. The same holds after the swap with the roles of k1 and k2 exchanged:

    (k2 − (M + m) y) (k1 − M y) = M² y²,   k1 > M y,   k2 > (M + m) y.          (B)

**Step 3. Order.** Since g_a(x) = 0, subtracting gives g_b(x) = m (k2 − k1) x. If k1 > k2 this is negative, so x lies strictly between the roots of g_b, and y < x. If k1 < k2 the same argument with the arrangements exchanged gives g_a(y) = m (k1 − k2) y < 0, so x < y. If k1 = k2 the two equations are the same equation.

**Step 4. The band.** Put t = M x / (M + m). Using g_a(x) = 0 to remove x², one finds

    (M + m)² g_b(t) = m (2M + m) k1 (k2 − M x),

which is positive by step 2. So t lies outside the two roots of g_b. It cannot lie above the fast one: step 2 gives M x < k2, so t < k2/(M + m) < (k1 + k2)/m, and step 1 applied to the swapped arrangement puts (k1 + k2)/m below its fast root. Therefore t < y, that is

    (M + m) y > M x,   and by the same argument with the arrangements exchanged,   (M + m) x > M y.

That is the band, with strict inequalities. The edges are approached when one spring is made far stiffer than the other: with k1 enormous the junction is nearly held still before the swap, so x is close to k2/M, while after the swap the two masses are nearly welded together, so y is close to k2/(M + m).

**Step 5. Exactly one answer.** Suppose springs k1, k2 have slow timings x and y. Subtracting the two characteristic equations removes the product k1 k2 and leaves a straight line:

    −α k1 + β k2 = γ,   α = (M + m) y − M x,   β = (M + m) x − M y,   γ = m M (x² − y²).

By step 4, α and β are both positive, so along this line k2 rises with k1. Along the branch (A), k2 falls with k1. A rising line and a falling curve meet at most once. That is uniqueness.

For existence, take any x, y with α and β positive, and look for the meeting point. Measure k1 from its asymptote, k1 = (M + m) x + u. Substituting the line into (A) gives

    α u² + B u − β M² x² = 0,   B = γ + α (M + m) x − β M x.

The product of the roots is negative, so there is exactly one positive u, and

    k1 = (M + m) x + u,   k2 = M x + M² x² / u.

Both are positive, and the point lies on the slow branch of (A), so x is the slow timing before the swap. The point lies on the line, so g_b(y) = g_a(x) = 0 and y is a timing after the swap. It is the slow one by step 2, because k1 > (M + m) x > M y, the last inequality being β > 0. So every pair inside the band is produced by these springs and, by uniqueness, by no others. On or outside the band, step 4 says no springs exist.

## What was proved and what was only checked

Steps 1 to 5 are algebra and hold for all positive values. The four identities they rest on (the curve (A), g_b(x) = m (k2 − k1) x, the expression for g_b(t), and the straight line) are confirmed in exact rational arithmetic on 2,000 random cases in `core.test.cjs`, so a slip of sign in this note would have been caught there.

The remaining tests are numerical and can only support the result, not prove it: 20,000 random chains all fall inside the band; round trips from 20,000 draws after excluding stiffness ratios above 50 recover the springs to better than one part in ten million; 10,000 random points inside the band each return springs that reproduce the timings given; and a walk along the curve of one timing shows the other timing changing in one direction only.

## Limits

- Real springs have mass and real swings are damped. Both shift the periods, and nothing here corrects for them.
- The recovery is exact only for exact timings. Close to an edge of the band a small timing error moves the answer a long way, because there one spring is far stiffer than the other and the clock barely feels it. The core reports how close to the edge a pair of timings is, but it does not turn timing error into error bars. That belongs to the lab.
- Only the slow mode is used. The fast mode carries further information that this note does not examine.
- m and M are taken as known. If the split of the total mass were also hidden, two timings would not be enough.
