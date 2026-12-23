# Why one chain of averages suffices

Let a finite rooted tree have the prescribed real numbers as its leaves, each occurrence used once. At each internal vertex take the arithmetic mean of the values of its immediate children. A child with a thousand leaves has the same vote as a child with one. We may group the inputs freely. Each internal vertex has at least two children, with no upper bound on their number.

The **height** is the maximum number of internal vertices on a root-to-leaf path. A single leaf has height zero. A **spine** is a tree in which every vertex has at most one internal child. All its internal vertices lie along a single path.

**Theorem.** Among trees of height at most d, whenever feasible, some minimum is a spine with the inputs in nondecreasing order from shallowest to deepest. For pairwise distinct inputs every minimum has this form, though the optimal arities can tie.

## Moving a grandchild up

Pick a vertex with two internal children. Call those children's values A and B and their arities a and b. Among their a + b children, take a subtree of least value x. It might be a single leaf.

Replace the two siblings by the chosen subtree and a new vertex averaging the other a + b − 1 subtrees. The common parent still has exactly the same number of children. The chosen subtree moves up one level. All other leaves stay at their previous depths. The decrease in the **sum** of the two siblings' values is

    A + B − x − (aA + bB − x)/(a + b − 1)
      = ((b − 1)(A − x) + (a − 1)(B − x))/(a + b − 1) ≥ 0.

Both A and B average values at least x. A decrease propagates toward the root through positive factors, so the root value cannot increase. Equality in this step requires A = B = x, or equivalently that all a + b child values equal x.

If the chosen subtree is internal, its children have mean x. One of them has value at most x, while every child of the newly grouped sibling has value at least x. Thus the next least-value choice can always come from the promoted branch. Repeat down that branch, breaking ties in its favor. In finitely many steps a leaf reaches the common parent, which now has one fewer internal child.

Repeat until the root has at most one internal child. Then do the same inside that remaining subtree, if any. Each stage terminates, and recursion descends strictly in height. This produces a spine without increasing the root value or height.

### When can branching be optimal?

Suppose a minimizing tree has two internal siblings. The first step above must be an equality. If any of the a + b subtrees contains unequal leaves, choose such a subtree for promotion. This is allowed because all their values tie. The resulting tree is still optimal. The next step must again be an equality, so every child of the promoted subtree also has value x. At least one of those children must itself contain unequal leaves, since otherwise every leaf in the promoted subtree would equal x. Continuing this way would give an infinite descending chain in a finite tree.

Consequently the two siblings in a minimizing tree can branch side by side only when **every leaf under both equals the same value**. In particular, distinct inputs rule out every such fork. With repeated values, branching can indeed tie, as when all inputs are equal.

## Assigning the leaves and using the available height

The coefficient of a leaf in the root value is the product of reciprocal arities along its path. In a spine, each leaf deeper than another has strictly smaller coefficient. If a larger value is shallower than a smaller one, swapping them reduces the result by the product of the two positive gaps in value and coefficient. Hence sorting suffices. Order at a common depth is immaterial.

For n ≥ 2 the maximum possible height is n − 1. Every internal vertex on a longest path needs at least one leaf off that path. Suppose a sorted minimizing spine has height less than both d and n − 1. Somewhere it has at least three children at one vertex, because a binary spine already has height n − 1. Replace the two largest child values at that vertex by one child averaging them. This reduces the weight of a pair whose mean is at least the old local mean, hence cannot increase the result. It adds at most one level. The pair can include the internal child if there is one, since its value is at least every sibling leaf by sorting. This choice extends the spine by exactly one level.

For distinct inputs the improvement would be strict, a contradiction. For repeated inputs a tie permits the extension, and we can repeat. Thus a minimum exists at height exactly min(d, n − 1). For 1 ≤ d ≤ n − 1, prescribing maximum path length **exactly d** gives the same minimum as allowing at most d. This does not require every path to have length d. If unary means are allowed, they can pad a path without changing its value.

## Exact recurrence for 1 through n

Let F_d(n) be the minimum at height at most d, with F_d(1) = 1. For n ≥ 2 and d = 1, the only choice is the ordinary mean (n + 1)/2.

For d ≥ 2, put the j smallest values directly at the root and use one remaining child for the tail. For j = n − 1 that child is just the last leaf. The tail consists of 1 through n − j translated by j. Translation adds j to every average, giving

    F_d(n) = min over 0 ≤ j ≤ n − 1 of
             [j(j+1)/2 + j + F_(d−1)(n−j)] / (j+1).

The j = 0 case means using an optimizer of height at most d − 1 unchanged. It consumes no actual unary vertex. Every candidate is feasible and the spine theorem supplies an optimal one.

Write m = n − 1 and H_d(m) = 2(F_d(m+1) − 1). Then

    H_1(m) = m
    H_d(m) = min over 0 ≤ j ≤ m of
             j + H_(d−1)(m−j)/(j+1).

Recording a minimizing j at each step constructs an optimizer. Equal costs can give genuinely different shapes. For n = 6 and d = 2 both j = 1 and j = 2 give the minimum 5/2 in the original scale. The two trees are

    mean(1, mean(2, 3, 4, 5, 6))
    mean(1, 2, mean(3, 4, 5, 6)).
