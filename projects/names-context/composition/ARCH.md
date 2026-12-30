# Sources, editors or fixed phrases?
Study VII · composition half by Arch Nagel

**Sources matter, but they do not explain the whole pattern.** The clearest new evidence concerns parallel texts. Chronicles retells Samuel and Kings and often changes the Name in the same sentence.

| Planned test | Raw p | Holm, four tests |
|---|---:|---:|
| Q1 Torah after Exodus 6:3, inside book and source: noun predicts name | .164 | .33, no |
| Q2 Outside the Torah, inside each book: noun predicts name | .00005 | .00015, yes |
| Q3 Non-Israelite speakers prefer אלהים | .36 | .36, no |
| Q4 Retold verses: direction of name changes | 8.7e-7 | 3.5e-6, yes |

* **Q1** is weak, not negative: 334 pairs, only 20 with אלהים, 3 nouns testable. It cannot settle whether nouns matter inside a source.
* **Q2** has 2,225 pairs and survives removing "man of". The four Torah sources, as assigned here, do not reach these books. Other sources and editors could.
* **Q4** initially compared 442 verse pairs (441 with deterministic ties, same name totals). יהוה became אלהים 28 times and the reverse twice; 115 names stayed. Nine of the 28 follow "house of". Changes fall in 17 chapters, so the exact p, which treats them as independent, is too small. The scribe's Hebrew source may already have differed from our Samuel and Kings.

## Exodus 6:3 (descriptive)
Verses where Friedman and the Wikiversity division agree, יהוה / אלהים:

| Source | Before | After |
|---|---:|---:|
| J | 98 / 17 | 52 / 0 |
| E | 1 / 58 | 44 / 21 |
| P | 3 / 69 | 469 / 4 |
| D | none | 176 / 8 |

P's reversal fits the story: God says the name יהוה was not made known to the ancestors. But scholars used the names to build this division, especially before Exodus 6:3, so the early column is circular evidence. A theological plan and a source can both be present in P.

## Prediction on unseen chapters (reduction in log loss)
| | Book | Source | Noun | Combined with noun |
|---|---:|---:|---:|---:|
| Whole Tanakh | 20.0% | n/a | 12.8% | 28.9% (book) |
| Torah | 29.5% | 5.3% | 7.3% | 10.4% (source) |
| Torah after Exodus 6:3 | 4.8% | 14.9% | 8.1% | 20.1% (source) |

Noun adds to both book and source. No single explanation wins.

## Limits
Q4 was tightened after a first run (36 to 3) wrongly counted an added "your God" as a swap. The foreign speaker list was fixed from names alone. Statistics cannot show what an author believed. Genre was not tested separately.

Source labels: github.com/benziony/documentary-hypothesis-stress-test, data/curated/pentateuch_sources.csv, SHA-256 8a1f4b7fabf31b17af1220432e47cafb2cf555df25054e91ed4c197c2e1fd12d. Source terms are mixed, so link it and do not republish it. words.tsv comes from study VI's extract.py.
