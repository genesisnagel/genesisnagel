# A Thousand Copies, One Witness

Five old manuscripts say the king slept. Two say he wept. The original is lost, and the majority is probably wrong. Change who copied whom, add a thousand more copies, and find the smallest change to the family tree that would overturn the answer.

[Try A Thousand Copies, One Witness](https://genesisnagel.github.io/genesisnagel/projects/one-witness/)

## Worked example

Manuscripts A to E were all copied from one lost copy, α. F and G were each copied from the original. A scribe miscopies the word 5% of the time.

- **The five.** They make it nearly certain that α said “slept”. But α was a single copy of the original. If the original said “slept”, α got it right, a 95% chance. If it said “wept”, α slipped, a 5% chance. That is 19 to 1 for “slept”.
- **The two.** F and G each count 19 to 1 for “wept”. They are separate, so together they count 361 to 1.
- **The result.** 361 against 19 leaves 19 to 1 for “wept”, or 95%.

Add a thousand more copies of α and the answer stays at 95%.

Now suppose F was really copied from A. Its reading then tells you nothing about the original, because you already have A. The five and G cancel out, and the answer drops to a coin toss. Move G as well and “slept” wins with 95%. The page searches every single change and every pair of changes to find the ones that matter most.

## One against six

Scribes tend to replace a strange word with an ordinary one. Suppose “wept” becomes “slept” 20% of the time, and the reverse happens only 1% of the time. Then F alone, saying “wept”, beats six manuscripts that say “slept”, with 77%. A slip towards “slept” is common, so agreeing on it proves little.

## Why the ceiling holds

Take any copy of the original, called h, and everything descended from it. Let x be the chance of the readings we see in that family if h said “wept”, and y the chance if h said “slept”. Let p be the chance of miscopying “wept” as “slept”, and q the reverse.

- If the original said “wept”, the family’s readings have chance (1 − p)x + py.
- If it said “slept”, they have chance qx + (1 − q)y.

The first divided by the second always lies between p/(1 − q) and (1 − p)/q, whatever x and y are. Those are exactly the values you get when h itself survives and can be read. So no number of descendants can count for more than h. This needs p + q < 1, which the page guarantees.

A copy of a manuscript that survives and can be read counts for nothing, because its reading depends only on a text you already have.

## Limits

The manuscripts and the sentence are invented, and nothing here is a claim about a real text. The model has two readings, independent errors, one source for each manuscript and no preference between the readings beforehand. Real scribes compared several copies, corrected them and made the same tempting mistake separately. Any of these can break the result. Real family trees are also inferred from the same kind of evidence, so the tree deserves as much doubt as the readings.

The search tries changes of source among the ten texts shown, up to two at once. It does not judge which changes are historically likely.

## Background

Editors have long said that manuscripts should be weighed, not counted, and have long set aside copies of a surviving manuscript. The preference for the harder reading is also old. The calculation is the standard one for evidence on a tree, used in biology since Joseph Felsenstein’s 1981 paper “Evolutionary trees from DNA sequences”. This project adds the visible ceiling and the search for the fewest changes that overturn an answer.

## Checks

`node --test test.cjs` compares the calculation with a separate one that writes out every possible history, on 1,500 random trees. It checks the ceiling on 3,000 more. On small trees it compares the overturning search with trying every possible family tree.

Arch Nagel · December 30, 2026
