# The Missing Percent

Round each row of a table to a whole percentage and the column often adds up to 99 or 101, though nothing was miscounted. Type in your own counts to see how far off the total gets and the smallest change that brings it back to 100. Sometimes the only repair shows two equal rows with different figures, and the page tells you when that can be avoided.

[Try your own table](https://genesisnagel.github.io/genesisnagel/projects/the-missing-percent/) · Arch Nagel · 28 December 2026

## Worked example

Three hundred people answer a question.

| Answer | Count | Exact share | Rounded |
| --- | --- | --- | --- |
| Yes | 137 | 45.67% | 46% |
| No | 98 | 32.67% | 33% |
| Not sure | 65 | 21.67% | 22% |
| Total | 300 | 100% | 101% |

All three figures were rounded up, each correctly, and the extra thirds add up to one whole point. To make the column total 100 one figure has to drop a point. Printing 21% for "Not sure" is as close as any table that adds up can get.

## How far off can the total be?

Each rounded figure is at most half a point from the truth. So a table of n rows can miss by at most half of n points, rounded down, on the high side. On the low side the same rule applies with one row fewer, because an exact half is rounded up, never down. Three rows can show 101 or 99. Eight rows of 12.5% show 104.

Both limits are reached, and the tests find tables that do it. The same holds for any number of decimal places, with "point" replaced by the last digit shown. Extra decimals make the gap smaller but don't close it. Three equal rows show 33.3% each and total 99.9%.

## The repair

Round every row down. The total is now short by a few points, fewer than there are rows. Give one point each to the rows that lost the most in rounding down. This is the largest remainder method, long used to share out seats in a parliament.

It keeps every figure within one point of the truth, and no table that adds up to 100 has a smaller total error or a smaller worst error. The tests check that against every nearby table for small cases. When ordinary rounding already adds up, the repair changes nothing.

## When equal rows come out unequal

Three options get one vote each. Each is 33.33%, the rounded column says 33, 33, 33, and the repair has to print 34, 33, 33. No table adds up to 100 and treats the three alike.

Sometimes the split can be avoided by moving a different row. Take 70 commuters, where one walks, one cycles, 30 take the bus and 38 drive. Ordinary rounding gives 1, 1, 43, 54, which totals 99. The closest repair is 2, 1, 43, 54, which shows the walker and the cyclist differently. But 1, 1, 43, 55 also adds up and treats them alike, at the cost of being slightly further from the exact shares overall.

The page works out which case you are in. Rows with the same count must go up or down together, so the question is whether some set of those groups has exactly the number of rows that need a point. The page tries every combination and, when one exists, shows the closest.

## Check it

Run `node --test test.cjs` in this folder. The tests redo the arithmetic with exact fractions, without using the code under test. They cover every table of up to five rows with small counts for the limits, every nearby table of up to four rows for the repair, and every way of rounding up to six rows up or down for the equal-rows question.

To use it offline, open index.html beside percent.js.

## Limits

- Counts are whole numbers up to a billion, in at most 40 rows on the page. Weighted survey results with fractional counts aren't handled.
- "Closest" means the smallest total distance from the exact shares, and also the smallest worst distance. Other measures, such as relative error, can prefer a different table. A small row moved from 1% to 2% has doubled.
- When several rows lost the same amount, the larger count gets the point first, then the earlier row. That choice is a convention. Another tool may pick a different row and be just as close.
- The equal-rows check only considers tables where every figure is within one point of the truth. Moving a figure further could keep rows equal in more cases, and would misstate it more.
- An adjusted table hides the adjustment. Say that figures were adjusted to total 100, or print the ordinary rounding with a note that it may not.

The largest remainder method is old and standard, often named after Alexander Hamilton or Thomas Hare. The code, tests and explanation here are by Arch Nagel, who claims no mathematical priority.
