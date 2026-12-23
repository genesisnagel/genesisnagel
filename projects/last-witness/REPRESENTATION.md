# The price of a pattern of ignorance

Suppose a committee publishes a single joint statement. Each signatory says only “I don't know whether p.” Which committees could teach **all their own signatories** that p is true? How many possible worlds are needed to explain the answers?

## Setup

Let N be a nonempty finite set of named agents. In a finite S5 model each agent i has a partition of the worlds into information cells. At a world x, write [x]ᵢ for its cell. The formula Kᵢφ holds at x exactly when φ holds throughout [x]ᵢ. The atom p is true at the actual world w. All agents are initially ignorant there, in the two-sided sense

> Iᵢ = ¬Kᵢp ∧ ¬Kᵢ¬p.

This says the cell contains worlds of both truth values. The speaker knows their own ignorance because the cell is the same throughout itself.

Each experiment starts from the original model. A nonempty coalition C publicly announces the conjunction of its members' Iᵢ. All clauses are evaluated **before** the update. Delete every world failing that conjunction and restrict every cell to the remaining worlds. The actual world survives. Because p is true there, each speaker is now either ignorant or knows p.

Assume **unanimous outcomes** for every C. Either all its speakers remain ignorant (call C safe), or all its speakers learn p. Outsiders need not agree. Write Δ for the safe sets together with the empty set by convention. A facet F is a maximal member of Δ under inclusion.

## Theorem

The possible Δ are exactly the downward-closed families containing all singletons. If Δ has m facets, the smallest realization has **m + 1 worlds**. In every minimum realization the valuation of p and the agents' actual information cells are uniquely determined up to renaming worlds.

### A test for surviving ignorance

Label each false-p world x by its initial set of ignorant agents

> T(x) = {i in N such that Iᵢ holds at x}.

Agent i remains ignorant at w after C exactly when there is a false-p world x in [w]ᵢ with C ⊆ T(x). Indeed, w supplies the true possibility and these are precisely the surviving false possibilities in the cell. This test applies to outsiders too.

For C = {i}, any initial false possibility in [w]ᵢ works, since i is ignorant everywhere in that cell. Every singleton is safe. If C is safe, each speaker in any nonempty subset D of C can reuse their witness for D. This proves downward closure even without unanimity.

### Lower bound in arbitrary S5 models

For each facet F, choose one i in F and a false witness x in [w]ᵢ for F. All facets are nonempty. We know F ⊆ T(x). If this inclusion were strict, announcing T(x) would still leave i ignorant. Since i belongs to T(x), unanimity would make T(x) safe, contradicting maximality. Hence **T(x) = F**.

One world has only one label. We need at least m distinct false worlds, in addition to the true w. This argument does not assume that speakers in a safe group use the same witness.

### Construction attaining the bound

Create w and one false world x_F for each facet F. For agent i, take the actual cell

> [w]ᵢ = {w} ∪ {x_F such that i belongs to F}.

Make every other world a singleton cell for i. Each i belongs to a facet, so every actual cell is mixed. At x_F precisely the members of F are ignorant. Thus C leaves exactly w and the false worlds whose facets contain C.

If C belongs to Δ, extend it to a facet F. Every speaker sees x_F as a possibility and stays ignorant. Otherwise w alone remains and everyone knows p. This realizes the prescribed pattern with unanimous outcomes.

### What is unique?

At equality the lower bound accounts for every world. There is exactly one true world and exactly one false world x_F per facet. Agent i is ignorant at x_F exactly when its cell contains the unique true world w. Therefore i belongs to F exactly when x_F lies in [w]ᵢ. This forces the stated actual cells.

The full partitions can vary. For each i, the remaining worlds outside [w]ᵢ are all false and can be partitioned arbitrarily without changing their ignorance labels. For example, let three agents have just the three singleton facets. Agent 1 can put the false worlds for 2 and 3 together or keep them separate. The two frames have different numbers of cells for 1. With the agents fixed, uniqueness of the full partitions holds exactly when each agent misses at most one facet. This claim concerns the language with just the atom p.

## Why unanimity needs checking

Take agents A and B, true worlds w and y, and false worlds x and z. The actual world is w. Use these cells, with vertical bars separating cells.

| Agent | Partition |
| --- | --- |
| A | {w,x} &#124; {y} &#124; {z} |
| B | {w,z} &#124; {x,y} |

Both agents know they are ignorant at w and each stays ignorant after their own announcement. At x both are ignorant, but B relies on y as a true possibility there. At y and z, A knows the truth value. The joint announcement leaves w and x. A still considers x possible at w. B's actual cell shrinks to w, so B learns p.

The set of all-safe groups is still downward closed, but a group outside it need not teach everyone. Here the same false world can satisfy both reports without being accessible from actuality to both speakers.
