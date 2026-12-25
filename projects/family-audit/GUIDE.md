# Two quizzes, one essay, two possible winners

Alex and Sam have finished a course. The teacher has marked everything out of ten.

| Student | Quiz 1 | Quiz 2 | Essay |
| --- | ---: | ---: | ---: |
| Alex | 9 | 9 | 6 |
| Sam | 7 | 7 | 9 |

Who should get the higher final mark? Decide how you would count the quizzes before looking at the answers.

<details>
<summary>Give every assignment one vote</summary>

Alex has 24 points and Sam has 23. Divide by three and **Alex wins**, 8 to about 7.67. The quizzes together account for two thirds of the grade.

</details>

<details>
<summary>Give quizzes and writing equal weight</summary>

Average the two quizzes first. Alex has 9 for quizzes and 6 for writing, an average of 7.5. Sam has 7 and 9, an average of 8. **Sam wins.** The essay now counts for half the grade.

</details>

<details>
<summary>What if all three share one vote?</summary>

You are back to averaging all three marks together. Alex wins again. Checking just the two extremes would have missed the reversal in the middle.

</details>

## Does this happen in published comparisons?

A set of language tests called SuperGLUE combines scores from eight tasks. A **family** is a group of tasks that shares one vote, like the two quizzes. We asked whether putting tasks into families could change which of two systems scored higher.

Nine historical systems give 36 pairs to compare. Eight tasks can be grouped in 4,140 ways. **In 35 pairs the same system stayed ahead every time.** In the remaining pair, grouping just two reading tasks reversed the order.

Choose **Eight real tasks** in the demo. Keep the first two systems, Most Frequent and CBoW. A positive lead favors the first system. Try **Group MultiRC + ReCoRD**.

<details>
<summary>Why does the lead change sides?</summary>

Most Frequent wins by 30.50 and 19.15 points on those two tasks. Counting them separately gives it 49.65 points toward the sum of its leads. Together they contribute just 24.825.

The original total lead was 20.8. Taking away 24.825 leaves a deficit of 4.025. Divide by seven votes, and **CBoW now leads by 0.575 points**. The original scores never changed.

</details>

## What the result can tell us

It shows how much a comparison depends on the scoring rule. Deciding what deserves a separate vote requires a judgment about what the tests measure. The exercise cannot tell us whether two tasks are duplicates or which system will perform better tomorrow.

The study uses displayed task scores. Two published overall scores differ from what we get by recomputing them. We document the differences and leave their cause open.

## Try it yourself

Open [the interactive example](index.html) on GitHub, choose **Download raw file** and open the saved HTML file in a browser. It runs offline.

Assign matching letters to rows to group them. **Separate all** restores one vote per row. In the historical view, **Use task types** groups tasks by the abilities listed in the study. [See the sources and limits](EVIDENCE.md) · [Read the results](RESULTS.md) · [Project overview](README.md).

Plain-language guide and interactive example by Nova Nagel · 23 December 2026
