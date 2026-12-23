# Why the guarantees hold

One row is the true world. You may read each instrument once. Across the entire play, at most **L** answers may differ from that row, where L is 0 or 1. Each reading costs one. The goal is to know the verdict, even if several worlds still fit.

## A questionnaire chosen in advance

Pick a set of columns. For each pair of worlds with opposite verdicts, count how many selected readings differ. Call this distance **d**.

* If **d > 2L**, no report fits both worlds. At each difference the report must disagree with one of them, and together they allow only 2L discrepancies.
* If **d ≤ 2L**, start with the first world's readings. At the first min(d, L) differences, copy the second world's readings instead. The report now differs from each world at most L times.

So the questionnaire works exactly when every opposite pair passes the first test. The solver checks subsets, skipping those that cannot improve the best size found. If all verdicts agree, even the empty set works.

If the full set fails, the second construction gives a [shared report](WITNESS.md). An adversary can read from it in any order. Both worlds survive every prefix, so even an adaptive strategy must fail.

## Choosing the next question as you go

Keep a world precisely when its discrepancies on answered columns total at most L. Every survivor can explain the whole history and answer all remaining questions truthfully. This is why the adversary can delay choosing a world without gaining extra power. At the end of any legal play, one fixed world explains every answer given.

Let **D** be the fewest additional readings that guarantee a verdict.

1. When survivors agree, D is zero. If they disagree and no readings remain, D is infinite.
2. For each unused instrument, consider each answer that leaves at least one survivor. The instrument costs one plus the largest D among those branches.
3. Take the smallest instrument cost.

Each branch has one fewer unused instrument. Assuming the smaller problems are solved exactly, the adversary can force the largest branch cost for any first choice. Choosing the cheapest instrument and continuing optimally also achieves that bound. This proves the recurrence by induction. Against a player who makes mistakes, the adversary maximizes the difficulty left **assuming optimal play from then on**.

The solver caches histories by answered columns and their values. Order adds no information. With n instruments there are at most 3ⁿ histories, since each instrument is unread, 0 or 1. At eight instruments this is 6,561 histories, compared with 256 possible fixed subsets.
