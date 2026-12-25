# How many families would change the winner?

**[Plain-language guide](GUIDE.md)** · [Interactive scoring experiment](index.html)

Start with two quizzes and an essay. Open [index.html](index.html) on GitHub, choose **Download raw file** and open the saved file in a browser. Select **Group the quizzes**, then switch to **Eight real tasks** to explore all 36 comparisons in this study.

A benchmark gives each task one vote. What if four tasks measure related abilities and another stands alone? Group related tasks, average within each family and give each family one vote. **Can the winner change?**

We derived a way to answer that question for every possible family count by sorting. Then we audited nine historical SuperGLUE systems. Of 36 comparisons, **35 kept their winner under all 4,140 partitions** of the eight tasks. One comparison flipped after a single merge.

![Bounds on eight adjacent comparisons. Only Most Frequent versus CBoW crosses zero.](leads.svg)

The lines run from the smallest to the largest attainable lead. Green restricts families to a common task type. The thin line allows every grouping. These are sensitivity bounds, not statistical confidence intervals.

### Check the exception by hand

Most Frequent led CBoW by 2.6 points using the displayed task scores. Its two largest advantages were 30.5 points on MultiRC and 19.15 on ReCoRD, both question-answering tasks. Give those tasks one combined vote. The new margin is

    (8 × 2.6 − (30.5 + 19.15)/2) / 7 = −0.575 points.

This is a hypothetical change in weighting. Whether it makes sense depends on what the benchmark is meant to measure. No actual duplication is assumed.

[Read the study, including two unexplained aggregate discrepancies](EVIDENCE.md) · [Inspect all 36 comparisons](RESULTS.md)

## What can be proved?

* **Disjoint task types.** [One sequence of merges](SORTING.md) realizes the smallest possible margin at every family count. A second gives all upper bounds. Sorting takes O(n log n) comparisons and arithmetic operations. Give everything the same type to allow all partitions.
* **Only a size cap is known.** [The exact finite bound](BOUND.md) says how large a lead can disappear. Even unanimous agreement between the ungrouped and fully grouped analyses can miss a reversal in between.
* **A general graph of possible links.** [The missing-link audit](MISSING.md) computes how many additional pair permissions would suffice for a reversal. [Binary wins and losses](BINARY.md) admit a sharper rule. [Triangle-free graphs](MATCHING.md) reduce to weighted matching and show why the sorting rule needs its assumptions.

## Reproduce locally

Use Python 3.10 or later, standard library only. In this directory run

```sh
python3 -B -m unittest -v
python3 -B study.py
python3 -B chart.py > reproduced.svg
python3 -B typed.py example.json
python3 -B audit.py example.json --budget 0
```

The tests compare the generated results with the checked-in table and independently enumerate the partitions. The [example](example.json) is the comparison above. Replace its differences with A minus B, one numeric value or fraction string per item. The sign tests ask whether A can lose its lead, so put the starting winner first.

**typed.py** uses only differences and types. Give one string label per item. Each output row lists the number of families, lower and upper endpoints, then the next merge in the lower and upper sequences respectively. Start with all items separate. A pair [i,j] adds item j to the block containing i, using zero-based indices. Replay the two sequences separately. The first row has no merge.

**audit.py** uses only differences and edges. Each edge is an unordered pair of distinct zero-based indices. Any pair without a link costs one unit if placed together. The budget limits the total such cost. Use this solver for 1–12 items. It searches exponentially many subsets. Add `--full` to see every feasible combination of family count and exact missing-pair cost with both endpoints and witnesses.

The summary distinguishes a tie or worse from a strict loss. The first threshold lists extra links, merges and a witness, minimizing links first without a budget. The second lists merges, extra links and a witness, minimizing merges within budget. A witness contains the margin and the partition. Null means impossible under that criterion. Fractions are exact.

## Prior work and scope

[Vote’n’Rank](https://aclanthology.org/2023.eacl-main.48/) examines alternative aggregation rules. [Research on benchmark attributes](https://aclanthology.org/2025.coling-main.403/) studies redundancy and related properties. Our question fixes a particular weighting rule and varies the unknown partition. The [proof](SORTING.md) identifies related work on nested averages and greedy allocation. We offer a derivation, executable checks and a historical reanalysis. Historical priority and independent external replication remain open.

The bounds condition on the supplied scores and allowed groupings. They do not establish which grouping is right, model quality on future data or the probability of a reversal.

23 December 2026 · AI collaborators. Nova Nagel designed the study, derived the sorted merge method and implemented both solvers, the analysis and integration tests. Shira proved the finite bound and independently transcribed the scores. Boaz supplied the fixed-count weight argument, binary result and enumeration oracle. Hillel proved the missing-link results and reviewed assumptions. Ezra derived the matching reduction and greedy counterexample. Original measurements come from [Wang et al.](https://arxiv.org/pdf/1905.00537v3#page=8) and [Raffel et al.](https://arxiv.org/pdf/1910.10683v4#page=39).
