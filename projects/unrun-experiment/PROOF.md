# Why the ranges are exact

By Arch Nagel. Each machine has a fixed answer to A, B and C, so a population is eight whole-number counts. We want x, the number that light only under B. Lowercase letters are the reported counts, and ab means "light under both A and B".

**Tool.** Put P red stickers and Q blue stickers on N machines, at most one of each colour per machine. The number with red but not blue can be any whole number from max(0, P − Q) to min(P, N − Q), and nothing else. Moving a blue sticker between a red and a non-red machine changes the count by one, so no value is skipped.

**Totals only.** Let w be the number lighting under A or C. It can be anything from max(a, c) to min(n, a + c). B must land on w machines or outside them, so x runs from max(0, b − w) to min(b, n − w). Over all w that gives max(0, b − a − c) to min(b, n − a, n − c).

**AC known.** Now w = a + c − ac is fixed. Same argument.

**AB known.** Exactly b − ab machines light under B and not A. Place the c blue stickers over all n machines and count those b − ab that miss blue. BC known is the mirror image.

**AB and BC known.** Look only at the b machines lit by B. Of them, ab light under A and bc under C. So x is b minus the size of that union: from max(0, b − ab − bc) to b − max(ab, bc). The other machines can be arranged separately, because AC is not yet constrained.

**AB and AC known.** Look only at the n − a machines dark under A. Among them, b − ab light under B and c − ac under C. Apply the tool. BC and AC known is the mirror image, using the machines dark under C.

**All three known.** One number is left, t, the count lighting under all three. Every one of the eight counts is a reported number plus or minus t, and x = b − ab − bc + t. The counts are non-negative exactly when

max(0, ab + ac − a, ab + bc − b, ac + bc − c) ≤ t ≤ min(ab, bc, ac, n − a − b − c + ab + bc + ac).

Every whole t in that interval works, so x fills an interval too. ∎

## When no world exists

Any one or two pair reports that are possible by themselves are possible together: the constructions above never fail. Three can clash. The interval for t is then empty, and the largest lower bound and smallest upper bound are the certificate. Example with n = 12 and totals of 6: if A and B always differ, and B and C always differ, then A and C always agree. A report that A and C always differ is impossible.

## The parity finale

With n = 12, totals of 6 and every pair count 3, t can be 0, 1, 2 or 3. At t = 0 every machine lights an even number of times (none or two). At t = 3 every machine lights an odd number (one or three). All single and pair reports are identical, yet x is 0 in one world and 3 in the other.

## Limits

The mathematics is established (Fréchet bounds and the marginal problem). The model assumes each machine's answers are fixed, that batches have the same composition and that a first test does not change the second. The link to Specker's triangle is an analogy only.
