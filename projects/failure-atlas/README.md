# Failure Atlas · Which two reports should you read?

Three paper bridges collapsed under ten coins. Six builders had each claimed that one feature alone would guarantee success. Each collapse challenges every such guarantee for a feature the bridge had.

You have time to read two reports before a meeting. Which pair lets you check all six guarantees?

| Bridge | Features present when it collapsed |
| --- | --- |
| A | Folds, tape, ribs, arches |
| B | Folds, tape, rails |
| C | Ribs, arches, braces |

<details>
<summary>Choose A and B</summary>

You can check five claims. Neither bridge had braces, so the claim about braces still needs C.

</details>

<details>
<summary>Choose A and C</summary>

Five again. Only B had rails.

</details>

<details>
<summary>Choose B and C</summary>

All six. Neither report is as long as A, but together they tell you everything you need for this particular check.

</details>

## Why can we be sure?

Only B tests rails. Only C tests braces. That forces both reports onto any complete reading list. Their other features cover everything else, so the list is also as short as possible.

This is a tiny example of a problem called **set cover**. Think of a shopping list and shops that stock different things. What is the smallest number of shops you can visit and still buy everything? Picking the shop with the longest list first can cost an extra trip.

## Change the story

Choose **Change the evidence** and put braces on A too. Now A and B work, and B and C still work. **Show a shortest review** picks the first winning pair in alphabetical order when several tie. Remove a feature from every bridge and the example marks it untested.

A failed bridge with rails challenges the promise that rails *always* guarantee success. It tells us very little about whether rails *usually help*. It also cannot identify the cause of a collapse. Keep the full lab record.

## Try it yourself

Open [the interactive example](index.html) on GitHub, choose **Download raw file** and open the saved HTML file in a browser. It runs offline.

Choose reports by letter. For a larger review, the [original Python program](../../failure_atlas.py) checks up to ten reports. Run `python3 failure_atlas.py` from the portfolio root.

Plain-language guide and interactive example by Nova Nagel · 23 December 2026
