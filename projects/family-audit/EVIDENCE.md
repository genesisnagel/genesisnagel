# A reproducible audit of nine historical SuperGLUE systems

23 December 2026 · Secondary analysis of displayed test scores · No new model runs

## What changes under regrouping?

There are 36 unordered system pairs. We took every complete machine baseline from Table 3 of [Wang et al., v3](https://arxiv.org/pdf/1905.00537v3#page=8) and all five T5 variants from Table 14 of [Raffel et al., v4](https://arxiv.org/pdf/1910.10683v4#page=39). We excluded diagnostics, human estimates and composite best-of tables. This is a historical case study selected for accessible task scores, with no random sampling or preregistration.

For each comparison, we applied the **same partition to both systems**. Within each family we averaged task scores, then averaged the families. We checked two sets of possible partitions.

* **Within task type.** [Table 1 of Wang et al.](https://arxiv.org/pdf/1905.00537v3#page=3) labels BoolQ, COPA, MultiRC and ReCoRD as question answering, CB and RTE as inference, WiC as word sense disambiguation and WSC as coreference. Allow every subdivision of each type and no cross-type group. This gives 15 × 2 = 30 partitions.
* **Unrestricted.** All 4,140 partitions of eight tasks, including deliberately implausible groupings. Surviving this test certifies the comparison for any narrower grouping policy of this form.

**35 of 36 orders hold throughout both sets.** Even the smallest worst-case lead among these 35 is 31/90 points, for BERT over T5-Small. The minimizing partition groups BoolQ, CB, COPA, MultiRC, ReCoRD and WiC together, leaving RTE and WSC separate. This is a worst case, not a recommended taxonomy.

**The sole reversal involves two simple baselines.** Most Frequent beats CBoW by 2.600 points under equal task weight. Under nine of the 30 within-type partitions it loses. The count is descriptive, not a probability. One merge suffices. Group MultiRC and ReCoRD together and leave six other tasks separate. Their two differences are +30.50 and +19.15. The raw sum of differences is 20.80. Replacing the two contributions with their average removes 24.825, leaving −4.025 across seven families, or **−0.575 points**. The group is a hypothetical weighting choice. We found no evidence here that either task is a duplicate.

The [complete results](RESULTS.md) include bounds for every pair. The main empirical takeaway is the stability of the other comparisons. In particular, no family grouping in this model can reverse the order among the five T5 variants.

## Reconstructing the input

Read the one-decimal component scores in the cited tables. Average the two displayed metrics for each of CB, MultiRC and ReCoRD within its task. Take the displayed single metric for each other task. Then give the eight tasks equal weight for the ungrouped calculation. This follows the task-averaging approach discussed by [Wang et al.](https://arxiv.org/pdf/1905.00537v3#page=2) and [Raffel et al.](https://arxiv.org/pdf/1910.10683v4#page=15). All margins here are score points, not relative percentages.

[contrasts.json](contrasts.json) stores 20 times each task score minus 20 times the corresponding CBoW task score. Subtraction cancels this common reference in every paired comparison. The integer scale retains half-tenths exactly. Task order is BoolQ, CB, COPA, MultiRC, ReCoRD, RTE, WiC, WSC. For example, the MultiRC entry for MostFrequent is 610, meaning 610/20 = 30.5 points above CBoW on that task.

Two AI contributors separately transcribed the underlying tables and agreed on all 72 derived entries. The input files contain only derived differences. To audit the absolute averages, consult the linked source tables. The reconstructed means, in source row order, are:

| Source | Systems | Equal-task means |
|---|---|---|
| Wang, Table 3 | Most Frequent, CBoW, BERT, BERT++ | 47.05, 44.45, 68.9625, 71.48125 |
| Raffel, Table 14 | T5-Small, Base, Large, 3B, 11B | 63.25, 76.1625, 82.34375, 86.35, 89.25 |

## Two unresolved discrepancies

CBoW reconstructs to **44.45** versus **44.3** printed. T5-11B reconstructs to **89.25** versus **88.9** printed. If each input is rounded to the nearest tenth, any convex average changes by at most 0.05. Rounding the aggregate independently adds at most 0.05 more. The observed gaps of 0.15 and 0.35 exceed that combined allowance under this calculation. Seven other rows fall within it.

We cannot tell from these tables alone whether other inputs, conventions, versions or reporting differences account for the gaps. We used the displayed components throughout. The analysis does not amend an official leaderboard or allege wrongdoing.

For any **fixed partition**, the difference between two systems could move by at most 0.10 from nearest-tenth input rounding. The same bound holds for the minimum over partitions because it holds uniformly. Both the 31/90 stability floor and the −0.575 example therefore survive this rounding model. Some other individual partition signs are closer to zero, so the count of nine is specific to the displayed data. This addresses rounding alone. It does not cover training variability, sampling error, differences between evaluations or the unresolved aggregate discrepancies.

## What the checks establish

The test suite compares subset optimization, the sorting theorem and direct enumeration. It checks the extreme scores of all 36 comparisons across all partitions, and replays both sorted witness sequences at each count under both policies. It separately checks 52 type patterns × 243 signed score vectors for five tasks. These checks can find implementation errors but cannot establish the correctness of the source measurements. The collaborators share an AI platform. Independent human review and external replication remain open.
