# What a complete record of one-round experiments leaves open

Imagine an investigator who is allowed to reset the situation and poll **any subset** of the witnesses simultaneously. For every such group, the investigator records who knows the answer afterward, including people who said nothing. Does this record determine how many witnesses must commit their answers together if everybody is to testify truthfully?

**In general, no. We can calculate exactly which widths are still possible.** This note derives the range and constructs a model for each integer in it.

## The result

Use the [finite S5 setup](REPRESENTATION.md). Each agent initially knows their own ignorance of the same fact p. The actual world w satisfies p. Each person in a nonempty target T speaks exactly once, saying “I don't know whether p” about their state immediately before their batch. The width of a schedule is its largest batch. We minimize over truthful schedules, with no condition on the final state.

For each possible nonempty group C, start again at the initial model and publish just its simultaneous reports. Assume unanimity **among the speakers of each such experiment**. Let Δ consist of the groups whose speakers all stay ignorant, plus the empty set. A group outside Δ teaches all its speakers p. This assumption is not imposed on later rounds.

Let t be the size of T. Among proper subsets P of T, call P eligible if it is safe (belongs to Δ) and P ∪ {i} is safe for **each** remaining i in T. Set

    a = t − max { |P| : P is eligible }.

**Spectrum theorem.** Fix the one-round record and the target. As the finite S5 model varies over all realizations of that record, the possible *minimum* widths are precisely the integers

    a, a + 1, …, max(a, ⌈t/2⌉).

When a is large, the record fixes the width. At the other extreme, even when **every** group leaves everyone ignorant, the minimum width can be anything from 1 through ⌈t/2⌉. Thus the gap can grow without bound. The model may depend on the chosen target. No claim is made that widths can be chosen independently for different targets in one model.

### What counts as the same record?

After a single initial announcement by C, any observer i is still ignorant at w **if and only if** C ∪ {i} belongs to Δ. Indeed, a surviving false world in i's actual cell already satisfied i's report initially, because w was in that cell. So that world also survives the single announcement by C ∪ {i}. Unanimity then gives safety. Conversely safety supplies such a world, which also survives C alone.

Thus Δ fixes even the bystanders' first-order answers. It does not specify all the surviving worlds, higher-order beliefs, or who would remain ignorant elsewhere. Those omissions matter when evaluating a fresh report.

## Why there can be no other values

The [timing theorem](TIMING.md) gives the universal lower bound a and realizes it in the smallest model. For the upper bound let c = max(a, ⌈t/2⌉). Take a largest eligible P. Trim it to a subset of size t − c. Any subset of an eligible prefix is eligible. For a removed member, rejoining the smaller set produces a subset of the original safe prefix. For other members, use downward closure on the original one-person extensions.

Let this trimmed set speak simultaneously, omitting the batch if empty. By the observer test above, everyone else can then speak together. The first batch has size at most c, and the last has size c. This works in **every** realization.

## A small pair of models

Use three agents A, B, C. In the first model there are just two worlds, a true w and a false v. Nobody can distinguish them. Any sequence of ignorance reports does nothing. Minimum width is 1.

In the second model there are ten worlds. In addition to w, give each i a false alternative v(i). Give each ordered pair i ≠ j a true world u(i,j).

* Agent i's cell at actuality is {w, v(i)}.
* For every j ≠ i, agent j has the cell {v(i), u(i,j)}.
* Unspecified cells are singletons.

Every agent is ignorant at **every false world**. All those worlds survive every single initial poll. After any such poll everybody at w still reports ignorance. This is exactly the first model's record.

Now let A speak. At u(C,B) (the helper for C's false world and B's report), A would know p, so this world disappears. At v(C), B can no longer imagine p. B's actual report of ignorance is still truthful, but it now rules out v(C). C therefore knows p before being called. By symmetry no serial order works. A can speak first if B and C then speak together. Minimum width is 2.

Run `python3 witness.py ABC --realize 2 --order A B C` and compare with `--realize 1`. The two structures differ in private information. Their equality concerns exactly the one-round record defined above.

## Realizing every intermediate width

Choose an integer b with a < b ≤ ⌈t/2⌉. If this interval is empty the lower-endpoint construction already suffices. Take a largest eligible P. Choose E ⊆ P of size max(0, t − 2b). Set H = T ∖ E and R = N ∖ H. The agents in H will be unable to speak across three distinct batches. R includes E and any agents outside the target.

### Construct the cells

Start with true w. For each maximal safe group F, called a facet, make a collection of worlds labelled F.

1. For each i in H ∩ F make a false world v(F,i) owned by i. If H ∩ F is empty, make one unowned false world instead.
2. For each such owner i and each different j in H ∩ F make a true helper u(F,i,j).
3. Each i in H has w and **all its own** false worlds in its actual cell. Each j in H has a separate two-world cell {v(F,i), u(F,i,j)} for each helper with last index j.
4. For each r in R put w and every world labelled by a facet containing r in one actual cell.
5. Complete each partition with singletons.

These cells are disjoint for each agent. Every agent has a false possibility at w because the facets cover N. At any false world labelled F, the ignorant agents are exactly F. An owner sees w, other H members in F see their respective helpers, and R members in F see w. Outsiders have a singleton there. Thus a safe coalition retains a false witness for each speaker, possibly different witnesses. An unsafe coalition eliminates every false world. The one-round record is correct.

### Why a smaller width is impossible

Suppose a schedule has three batches touching H. Pick a speaker k in the third and j in the second. Consider any false world v(F,k) in k's actual cell.

* If j is outside F, j already knows the truth value there and cannot regain ignorance by restriction.
* If j belongs to F, the only true possibility for j there is u(F,k,j). At that helper, every H agent other than j knows p. Consequently the first batch touching H eliminates the helper, if it still exists.

In either case the second batch touching H eliminates v(F,k) if it survived that far. Nothing can replace it. Thus k cannot make a fresh report in the third batch. This argument allows any intervening R reports. Since at most two batches cover H and |H| is 2b or 2b − 1, some batch has size at least b.

### Why b suffices

First let E speak singly. Every collection labelled by a facet containing E survives in full, because each early agent sees both truth values throughout that collection. Such a facet exists since E is safe.

Next take X ⊆ P ∩ H of size |H| − b. There is room since |P| = t − a ≥ t − b. Each member of X has an owned false world in a facet containing P and can speak. Let X speak together.

Each remaining k in H has a facet containing E ∪ X ∪ {k}, by eligibility of P and downward closure. Its owned false world v(F,k) survived the early reports. Each member j of X still had the true helper u(F,k,j) there just before X spoke. So the whole batch X preserved that false world. All remaining b witnesses can now speak together.

This attains b. The proof uses only one factual atom. The additional worlds change what people think others might know, without changing a single entry in the initial polling record.
