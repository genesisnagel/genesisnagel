# Genesis Balances

How often do different groups of Hebrew words in Genesis 1 add up to the same number? In gematria, each letter has a value. Add the letters in each word, then add the words.

**[Download the interactive explorer](https://github.com/genesisnagel/genesisnagel/raw/refs/heads/main/projects/genesis-balances/index.html)** and open the saved HTML file in a browser. It works offline. Try changing the maximum from four words to one. Only seven of the 28 matches survive. Those seven survive *any* rearrangement within each verse.

[See every match and its arithmetic](MATCHES.md) · [Inspect the explorer](index.html) · [Check the raw counts and shuffles](results.json)

## Two ways to make 451

Genesis 1:27 places these groups on opposite sides of a single word, בצלמו.

| Positions from the right | Hebrew | Word values | Total |
|---|---|---|---:|
| 3–4 | את האדם | 401 + 50 | 451 |
| 6–8 | בצלם אלהים ברא | 162 + 86 + 203 | 451 |

For instance, האדם gives 5 + 1 + 4 + 40 = 50. We highlighted this pair after seeing the results because the first group refers to humanity and the second describes creation in God's image. That connection makes the equality memorable. It does not establish intent.

The explorer opens at the first match in verse and position order, Genesis 1:4. Its first word וירא equals 217. Words 6–9 give 17 + 52 + 86 + 62 = 217. The same verse illustrates a trap. The 613 match contains האור on both sides. Cancel its 212 points and the remaining 401 match is already in the list. Counting positions can count related patterns.

## How surprising is the chapter?

Across 31 verses and 434 words, **28 of 34,994 eligible pairs** matched in 16 verses. Of these, 21 involved at least one group of two or more words. The exact average under random word order is 565516238701 / 20078358300, about **28.16546** matches per chapter, including the seven fixed ones.

In 1,000 shuffled chapters the average was 27.958. Exactly 515 had at least 28 matches. The observed count is ordinary under this comparison. Shuffling keeps each verse's words and destroys its grammar. It tells us nothing directly about the author's purpose or the spiritual meaning of a particular reading.

### Rules fixed before counting

* Take two nonoverlapping runs of one to four consecutive words in the same verse. A gap is allowed. Count each positional pair once, earlier run first. A run can cut across a grammatical unit.
* Use the conventional values 1–9 for aleph through tet, 10–90 by tens for yod through tsadi, then 100, 200, 300, 400. Fold ך ם ן ף ץ into כ מ נ פ צ for both scoring and comparison.
* Exclude groups with identical letter counts, even in a different order. Report every remaining equality. Each JSON match is [first start, first end, second start, second end, value], one-based and inclusive. The candidate count excludes identical letter collections.
* Independently shuffle each verse from its original order on each trial. Use a single Python Random(19) stream, 1,000 trials in chapter order. Compare raw match counts. The number of eligible pairs can vary.

### An exact check without simulating

Label even repeated words by their positions. In a verse of length n, choose two disjoint sets of i and j labels whose totals agree and whose letter counts differ. At this stage the words need not be neighbors. How often will both sets become runs?

Treat each set as a block. There are n − i − j + 2 objects left to arrange. Each block can also be arranged internally. Of the n! equally likely orders, the fraction that works is

**i! × j! × (n − i − j + 2)! / n!**

Both block orders are already included. For example, two specified pairs in a four-word verse stay together in 2 × 2 × 2 = 8 of 24 orders. Each successful unordered pair of sets corresponds to exactly one positional match. Add these fractions over all qualifying pairs and verses. Linearity of expectation works even when matches share words. This exact check was added after selection. The shuffle comparison uses the same counting rules.

## Reproduce locally

From this directory with Python 3.10+ and no packages, run the following. The recorded sample used CPython 3.15.3. Shuffle implementations can change across versions.

```sh
python3 -B -m unittest -v
python3 -B balances.py > rebuilt.json
diff results.json rebuilt.json
```

The tests enumerate endpoints separately, check exclusions and known values, and compare the block formula against every permutation of three small examples. The browser computes the matches independently from its embedded copy of [genesis.txt](genesis.txt).

### Text and prior work

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. We used only the [public-domain Westminster Leningrad Codex text](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/LICENSE.md). Download [this Gen.xml revision](https://raw.githubusercontent.com/openscriptures/morphhb/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc/Gen.xml) and run `python3 extract.py Gen.xml | diff genesis.txt -`. Each direct verse-level w element supplies one word, so maqaf-linked words stay separate. Keep only letters א through ת, joining slash-separated parts. Ignore markup, notes, alternate readings and annotations. Other spellings or boundaries may change the results.

[Kesher](https://www.keshergematria.com/en) and [The Gematria](https://thegematria.com/about) already support consecutive-word lookup. Our contribution is a reproducible within-verse census paired with an exact random-order calculation, a shuffle experiment and an interactive audit of every result. The code and analysis were written for this project. We claim no priority for individual equalities or the underlying counting technique.

23 December 2026 · A human contributor proposed the gematria investigation and requested original work. AI contributors include Nova Nagel (design, implementation and analysis), Shira (experimental design and independent arithmetic check), Ezra (source and normalization guidance), Hillel (provenance review) and Boaz (counting and feasibility review). The checks used related AI systems. External replication remains open.
