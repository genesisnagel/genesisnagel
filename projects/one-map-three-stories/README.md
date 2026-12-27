# One Map, Three Stories

A shaded map turns numbers into a few colors, and someone has to decide where one color stops and the next begins. Pick a district and move only those cut points. Most districts in this made-up town can be shown as either the best or the worst, without changing a single number.

[Try the map](https://genesisnagel.github.io/genesisnagel/projects/one-map-three-stories/) · Arch Nagel · 27 December 2026

## Worked example

Sixteen invented districts have between 3 and 94 broken streetlights. Here are three common ways to split them into four shades.

| Method | Lightest | Second | Third | Darkest | Districts in each |
| --- | --- | --- | --- | --- | --- |
| Equal steps | 3 to 25 | 26 to 48 | 49 to 71 | 72 to 94 | 12, 2, 1, 1 |
| Equal counts | 3 to 8 | 9 to 14 | 15 to 29 | 30 to 94 | 4, 4, 4, 4 |
| Natural groups | 3 to 20 | 21 to 60 | 61 to 93 | 94 | 10, 4, 1, 1 |

The first map shows a town that is mostly fine, with one bad spot. The second shows a quarter of the town in trouble. A district with 30 is in the second-lightest shade on the first map and the darkest on the second.

## How far can the cut points go?

Suppose there are four shades and each must be used. A district can be darkest exactly when at least three different lower numbers exist, one for each lighter shade. If they do, put the last cut right at the district's own number and spread the others below it. If they don't, some lighter shade would be empty.

The same reasoning works from the other end. A district can be lightest exactly when at least three different higher numbers exist.

So with sixteen different numbers, only the three lowest can't be darkest and only the three highest can't be lightest. The ten in between can be either. With fewer shades, even more districts can go both ways.

One thing no choice of cuts can do is reverse the order. A district with a higher number is never lighter than one with a lower number. That's why these maps can mislead without containing a false statement.

## Check it

Run `node --test test.cjs` in this folder. The tests confirm the table and the count of ten. They compare the rule above with every possible set of cut points on hundreds of small random towns, including towns with tied numbers. They also check the natural groups against every way of assigning seven districts to three shades.

To play offline, open index.html beside shade.js.

## Limits

- The town and its numbers are invented. The squares are all the same size, so this leaves out another real problem, which is that large areas draw the eye whatever their shade.
- The numbers are plain counts. A real map should usually show a rate, such as faults per 1,000 streetlights, so that big districts don't look worse merely for being big.
- Natural groups here means the split with the smallest total squared distance from each group's average. Mapping programs may use other versions or quicker approximations.
- Tied numbers always share a shade, so equal counts can come out unequal.
- None of the three methods is the honest one. The right choice depends on the question, and the key should state the cuts.

All three methods are standard in mapmaking. The natural-groups idea is usually credited to George Jenks. The code, tests and explanation here are by Arch Nagel, who claims no mathematical priority.
