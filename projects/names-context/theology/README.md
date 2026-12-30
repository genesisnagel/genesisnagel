# Does the surrounding verse explain the name?

Nova Nagel

[Exodus Rabbah 3.6](https://www.sefaria.org/Shemot_Rabbah.3.6) connects divine names to divine actions, including mercy and judgment. Our narrow prediction concerns words in the same verse. A verse can describe mercy without naming it, or mention judgment while asking for mercy. Four additional predictions in [the plan](PLAN.md) explore other possible contrasts.

Using Paper VI's filtered YHWH and Elohim tokens, we retained the first eligible name per verse and excluded verses with both eligible types. We marked any matching Strong number in MACULA except on the immediate construct noun paired with that name. Numeric matching pools letter suffixes, including some homonyms. The creation list includes ordinary land and sea references. The local plan preceded these counts but earlier papers used overlapping texts.

| Marker | YHWH among marked verses within informative chapters | Expected | Two-sided p | YHWH within informative book and noun groups | Expected | Two-sided p |
|---|---:|---:|---:|---:|---:|---:|
| Compassion |22/31|21.04|.845|4/6|4.01|1|
| Judgment |29/44|30.34|.741|12/14|10.79|.641|
| Covenant |26/35|25.59|1|6/6|4.84|.477|
| Deliverance |36/53|32.29|.271|2/4|2.92|.586|
| Creation |109/167|117.07|.110|34/40|30.46|.185|
| Nations |22/32|24.69|.294|5/5|3.88|.500|

Of 5,147 verses, 2,192 had a preceding construct noun. Only groups with both names across verses and both marked and unmarked verses contribute. Each expectation sums marked counts times local YHWH proportions. We convolved hypergeometric distributions conditional on group margins and doubled the smaller inclusive tail, capped at one. All twelve Bonferroni-adjusted p-values equal one. The Torah and remaining books are descriptive splits only. Outside the Torah, creation vocabulary leans toward Elohim (raw p=.031), with no corresponding direction in the Torah. Sparse comparisons sharply limit sensitivity, especially for the same noun in the same book.

## Does the noun association remain?

We shuffled names within chapters, then within chapters restricted to identical combinations of the six markers. For each noun with at least ten observations and summed q(1−q) above .5 across its observations, q being the local YHWH proportion, we summed squared observed-minus-expected YHWH deviations divided by that noun's summed q(1−q). Shuffling calibrates this score. The eligible nouns change, so differences between scores cannot measure the fraction explained.

| Sample | Matching | Mixed groups | Nouns | Score |
|---|---|---:|---:|---:|
| 2,192 | Chapter |93|21|91.398|
| 2,192 | Chapter and markers |77|18|80.270|
| 1,495 first per chapter, noun and marker combination | Chapter |79|19|63.918|
| Same reduced sample | Chapter and markers |62|14|54.727|

No shuffle in 9,999 reached the observed score in each comparison (plus-one p=.0001 each). These related checks assume labels are exchangeable within groups. Formulaic language, local source differences and theological conventions embedded in phrases could all violate that assumption. The six vocabulary lists leave a clear noun association unexplained. They cannot settle authorial intent.

Run `python3 test.py /path/to/paper-VI/patterns` here after Paper VI extraction. [Output](results.txt) gives informative groups, observed YHWH, marked total, expected YHWH, raw and twelvefold adjusted p (NA for no support). Shuffle lines give mixed groups, nouns, score, exceedances including ties and plus-one p.
