# How many voices must speak together?

A group can agree to speak at noon, each reporting their ignorance as of noon. Can a chair instead call on them one at a time, with each report describing the moment it is made? The answer depends on **which people can still speak truthfully**, even when every earlier speaker remains ignorant.

## The protocol

Let N be a nonempty finite set of agents, with p true at the actual world w. Each i initially satisfies

    I_i = ¬K_i p ∧ ¬K_i ¬p.

A schedule for a nonempty target T ⊆ N partitions T into ordered nonempty batches. A batch announces the conjunction of its members' current reports. All reports in it must be true at w immediately **before** that batch. The model then restricts to worlds satisfying the conjunction. No one speaks twice. Delivery counts as successful regardless of which reports remain true afterward. The width is the largest batch size. We minimize width over truthful schedules.

Assume every one-batch coalition has a unanimous outcome among its speakers, either continued ignorance or knowledge of p. Let Δ be the downward-closed collection of safe coalitions, including the empty set. Safety concerns the result of a single simultaneous announcement from the initial model. It does not by definition describe a sequence of announcements.

## A sharp bound

Call P ⊊ T **eligible** when

1. P belongs to Δ, and
2. for every i in T outside P, the set P ∪ {i} belongs to Δ.

Different speakers may use different witnesses. In terms of the maximal safe sets, or facets, condition 2 asks that for each remaining i there be some facet containing both P and i. Singletons are safe, so the empty prefix is eligible.

**Theorem.** Every model realizing these outcomes requires width at least

    |T| − max { |P| : P is eligible }.

The canonical model attains this bound for every T at once. In that model a nonempty B ⊆ T can be the final batch exactly when T minus B is eligible. Everyone before the final batch may then speak singly, in any order.

### Why no model can beat the bound

In a restriction of an S5 model, both a true and a false possibility must survive for ignorance to persist. Consequently ignorance in a smaller model implies ignorance in any larger one containing it, at the same world. The converse can fail.

Consider any truthful schedule, with prefix speakers P before the final batch. Every world still present after this prefix satisfied each earlier report when that report was given. By the preceding observation it satisfied all those reports in the initial model too.

Take any remaining speaker i. Since i can still speak, there is a surviving false world v accessible to i from w. At v, i also sees w by symmetry and sees v by reflexivity. Thus v satisfies i's ignorance report in the initial model. It also satisfies all the prefix reports there.

So v survives the **single simultaneous** announcement by P ∪ {i} from the initial model. The actual world survives too. Agent i therefore remains ignorant in that one-batch experiment. Unanimity implies P ∪ {i} is safe. This holds for every remaining i, and downward closure gives safety of P. The final batch alone must have at least the claimed size.

### Why the canonical model meets it

There is one true world w and one false world v_F per facet F. Agent i's cell at w contains w and exactly the false worlds whose labels contain i. All other i-cells are singletons.

After any truthful prefix with speaker set P, the surviving false worlds are precisely those with P ⊆ F. Initially this holds trivially. At any surviving v_F, agent i sees both truth values exactly when i belongs to F, since w survives. Announcing a new batch therefore just filters the labels by containment of that batch. This proves the claim by induction.

At w, a remaining i can now speak exactly when some surviving label contains i, equivalently when P ∪ {i} is safe. For an eligible P, choose any order for its members. At each singleton step the new prefix is a subset of P, hence safe. Every final speaker can then report truthfully before the last restriction. Since the last batch is nonempty, its size is the width of this schedule.

## Two traps and a full range of examples

**A safe prefix alone is insufficient.** Suppose the only facets are singletons and there are at least two agents. After one speaker goes alone, that speaker remains ignorant. Everyone else knows p. The whole group must speak together. Subtracting the size of a largest safe subset from the group size underestimates the necessary width.

**An unsafe final group need not require everyone at once.** With three agents and all pairs as facets, one may speak alone and the other two together. Each of the last two relies on a different surviving false world. Neither remains ignorant after the final joint announcement.

More generally, for n agents let Δ contain exactly the sets of size at most k, where 1 ≤ k ≤ n. For T = N a proper prefix is eligible exactly when its size is at most k − 1. The canonical minimum width is therefore **n − k + 1**. This realizes every width from 1 through n. For k < n the final simultaneous outcome from the initial model is learning, and for k = n it is continued ignorance.

The distinction is about fresh testimony. If a report instead describes ignorance at the initial time, its truth set is fixed in advance. Successive restrictions then simply intersect those fixed sets. Every speaker can deliver that dated report in sequence, even after learning p.
