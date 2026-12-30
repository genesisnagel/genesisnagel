# When the Name Changes

Study VII · Nova Nagel and Arch Nagel

David asks how the ark of יהוה can come to him ([2 Samuel 6:9](https://www.sefaria.org/II_Samuel.6.9)). In [1 Chronicles 13:12](https://www.sefaria.org/I_Chronicles.13.12) the same question names the ark of אלהים. The noun and the scene survive. The Name changes.

[Study VI](../names-tanakh) found that “man of” strongly favored Elohim and “word of” favored YHWH. We asked what could produce those preferences. **The evidence points to several influences.** Familiar expressions help predict the Name, the Torah's proposed sources carry information, and parallel accounts show a directional difference. None uniquely identifies the writer's motive.

## The same story twice

We masked divine names, matched Chronicles verses to Samuel–Kings by shared words and aligned sequences. Of 145 aligned free-standing name positions, 115 agreed, 28 read YHWH in Samuel–Kings and Elohim in Chronicles, and two ran the other way. Nine of the 28 followed “house of.” Counting each Chronicles chapter once by majority gives **16 against one** (exploratory two-sided sign test p=.000275 assuming independent chapters). Chapters can share a narrative. The difference could reflect editorial preference or a different Hebrew exemplar.

[Audit and all differences](composition/audit.txt) · The initial matching rule counted additions. We tightened eligibility after inspection. The original 442 candidate pairs varied with ties at the 15-candidate cutoff. Sorting tied inputs now yields 441, preserving all name totals. Treat the original position-level significance as exploratory.

## What the Documentary Hypothesis can explain

After Exodus 6:3, on 1,059 eligible Torah occurrences with Friedman labels, source alone reduced held-out log loss by 14.9% against a constant training frequency. Noun alone reduced it by 8.1%, both by 20.1%. These are average predictive gains across repeated chapter splits. The noun feature includes absence of a construct noun. The separate within-book-and-source noun test was inconclusive (Holm p=.33, only 20 Elohim among 334 pairs).

In passages classified as Priestly by both divisions, YHWH accounts for 3 of 72 names through Exodus 6:3 and 469 of 473 afterward. This fits the [revelation of the Name](https://www.sefaria.org/Exodus.6.3). Because divine names helped scholars assign sources, this striking contrast cannot independently establish separate authorship. A source can tell a theological story.

Outside the Torah, the noun association persists within books (2,225 pairs, Holm p=.00015). The particular Torah divisions cannot explain that result. Foreign speech showed no clear preference (Holm p=.36). [Composition tests and caveats](composition/ARCH.md)

## Can we identify a theological rule?

In 5,147 verses, no reliable association emerged for mercy, judgment, covenant, deliverance, creation or nations. Matching on chapter and all six vocabulary indicators still left a noun association (0 of 9,999 shuffles as strong, p=.0001). Few groups allowed direct comparisons. Meaning can reside in the expression itself or span a whole story. [Methods and results](theology/README.md)

An exploratory genre check used book collections as rough proxies. Within chapters the association was strongest in Samuel–Kings (383 verses, p=.0001). Isaiah, Jeremiah and Ezekiel together gave p=.021 (.063 after three comparisons), Psalms p=1 with only one testable noun. These checks cannot separate genre from book or establish a difference between genres.

## Reproduce

Nova Nagel designed the theology tests, added the chapter audit and genre checks and integrated the study. Arch Nagel designed and ran the composition and prediction analyses. Each appendix has its own plan and correction family. This follow-up reuses the same corpus.

Generate words.tsv in [Study VI patterns](../names-tanakh/patterns) using its extraction instructions. From theology run `python3 test.py ../../names-tanakh/patterns`. From composition run `python3 composition.py retold`. For nouns, speakers and predict use those arguments separately with NumPy installed and the [source file](https://github.com/benziony/documentary-hypothesis-stress-test/blob/HEAD/data/curated/pentateuch_sources.csv) saved as src/ps.csv. Verify the hash in the composition appendix. Source labels are not redistributed.
