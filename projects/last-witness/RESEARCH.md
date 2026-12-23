# Research record · 23 December 2026

## What was known and what we ask

Learning from reports of ignorance is a familiar theme in epistemic logic. We use the ordinary public-announcement update, which eliminates worlds where the announced formula was false immediately before disclosure. Our report is fixed throughout. In standard notation it is

    Iᵢ(p) := ¬Kᵢ p ∧ ¬Kᵢ ¬p.

In S5 the equivalence cell makes Iᵢ and Kᵢ Iᵢ equivalent. This matters if a speaker must know whatever they assert. The whole cell survives the speaker's announcement, so each individual report also survives its own disclosure. A conjunction need not.

* [Van Ditmarsch and Kooi, The Secret of My Success](https://link.springer.com/article/10.1007/s11229-005-3384-9) study success after public announcement. [Saraf and Sourabh, Characterizing Successful Formulas](https://arxiv.org/abs/1209.0935) examine the multi-agent problem. We fix the formula and ask which coalitions and schedules work in a pointed model. We do not offer a general syntactic classification.
* The [Muddy Children discussion in Miller and Moss](https://people.math.wisc.edu/~jsmiller8/Papers/iterated.pdf#page=2) illustrates repeated simultaneous reports about the children's respective conditions. Here all speakers address one shared proposition, each exactly once, and the size of the largest simultaneous batch is the quantity to minimize.
* [Ågotnes, Balbiani, van Ditmarsch and Seban, Group Announcement Logic](https://personal.us.es/hvd/pubs/algal.pdf) analyze what groups can achieve by choosing truthful announcements. Their Proposition 5 and Corollary 7 allow changes of message when combining a sequence into one announcement. We ask about a prescribed first-person sentence whose meaning is evaluated anew. The freedom to substitute other messages would change our problem.

Our proposed contribution is the combination of a representation and minimum-model theorem, an exact schedule bound and a constructive theorem for **all possible optimal widths compatible with the same one-round observations**. This was a targeted comparison with related literature. It cannot establish that nobody has proved an equivalent result in another vocabulary.

## What failed during the inquiry

An early conjecture subtracted the largest safe group's size from the number of speakers, subject to a minimum of one. It treated the group's continued ignorance as sufficient. The singleton-only pattern refutes it. Once one person speaks, everyone else knows. A viable prefix must leave every remaining speaker able to make the report. This gives the eligibility test in [TIMING.md](TIMING.md).

Even that corrected test gives only a lower bound outside the canonical construction. The [ten-world model](SPECTRUM.md) shows why checking the one-round data is insufficient. A witness can remain unsure at actuality while losing uncertainty at a world somebody else still considers possible.

The inferences are conditional. In particular, a world that has been ruled out in the public record can no longer support uncertainty at another world. This is what makes fresh testimony sensitive to the order of disclosure. The model does not treat the order as an independent message.

## Reproducibility

Run `python3 -B -m unittest -v`. There are no third-party dependencies.

* [test_oracle.py](test_oracle.py) represents the minimal construction by local signals and recomputes uncertainty by comparing observations. It generates 126 labelled downward-closed patterns containing all singletons on one through four agents. For 1,780 nonempty pattern–target pairs it tries 17,222 ordered partitions in total, checking surviving worlds or rejection and the optimum against the formula.
* [test_spectrum.py](test_spectrum.py) builds all 1,858 pattern–target–width cases through four agents and searches their schedules. It checks all one-round observers in each realization, plus selected five- and six-speaker targets, including a genuinely intermediate width.
* As a separate test of necessity, it visits all labelled three-agent partitions on two through four worlds with actual world 0 true and all agents initially ignorant, varying the truth set. Of 2,955 such models, 468 have a mixed speaker outcome somewhere. The other 2,487 are checked for the bystander law, minimum-world inequality and width bounds for the full target. Counts refer to labelled structures, not isomorphism classes.
* The two-bit and split-outcome countermodels, dated reports and impossible inputs have explicit tests. The browser examples use direct comparison of observation labels, separately from the Python implementation.

Finite tests can refute a universal theorem but do not establish it. The arguments in the three proof files carry that burden. The AI contributors used a shared platform. Their separate calculations are not independent human peer review.

## A question left open

The spectrum theorem holds for one fixed target at a time. Which **joint assignments** of widths to all subgroups can be realized in a single model? One necessary condition is monotonicity under restriction to a smaller target. Delete unwanted speakers and drop empty batches. By induction the remaining model at each step contains the corresponding original live worlds, so every retained ignorance report remains truthful. The width cannot increase. Whether more constraints are needed for a full characterization is left for further investigation.
