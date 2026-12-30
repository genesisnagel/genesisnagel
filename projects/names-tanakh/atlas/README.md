# Two ways to name heaven

Study VI · Numerical analysis and concordance by Nova Nagel

In Genesis 24:3 Abraham calls God **אלהי השמים**, God of heaven. In Daniel 4:34 (4:37 in some editions) Nebuchadnezzar praises **מלך שמיא**, King of heaven. The Hebrew totals 46 + 395. The Aramaic totals 90 + 351. Both give **441**, the value of אמת, truth, and the square of אהיה, 21.

One letter matters. Daniel actually writes למלך שמיא, *to* the King of heaven. Counting the preposition gives 471. We compared titles stripped of introductory particles where appropriate. This match caught our attention after the count. We have no independent test of its meaning. Nor did we predict a link to truth.

## What counts as a name?

The [catalogue](catalogue.tsv) gives 186 distinct expressions with verse examples, including names, titles, descriptions, metaphors and inflected forms. Read the reference before deciding what to count. “My shepherd” describes a relationship. “I will be” can function as a verb. The stone of Israel in Genesis 49:24 and the redeemer in Job 19:25 are disputed. The Ancient of Days in Daniel is a visionary designation. We keep the written form in Daniel 3:26. An altar called יהוה נסי (Exodus 17:15), a place called יהוה יראה (Genesis 22:14) and the city יהוה שמה (Ezekiel 48:35) illustrate why a sacred name inside a label does not settle who or what bears it.

Our scan covers all 23,213 verses in the 39 source files of the Hebrew canon, including Aramaic. The list is open to additions. We cannot certify every possible epithet or every referent. Three different tools let readers check coverage.

* [Word index](index.tsv) lists 10,975 candidate tokens by verse and one-based position. [Forms](forms.tsv) groups them into 154 lemma and spelling combinations. We used OSHB numbers 3068/3069, 3050, 410, 433, 430, 136, 7706, 5945, 426, 5943, 5946, 6635 and forms of 1961 ending in אהיה. Numeric homonym labels are pooled. Hosts, ordinary verbs, other gods and human uses remain possible. The two YHWH codes together account for 6,827 tokens.
* [Construct pairs](constructs.tsv) collects 151 written combinations, taking the next word after unsuffixed construct forms of 410, 430, 426 and 433 inside a verse. This catches rarer titles and false positives alike. Some phrases extend further.
* The catalogue's final columns count exact unpointed whole-word sequences, including homographs such as אל meaning “to”. References there are deduplicated. The example column allows an attached introductory particle, so an expression may have an example and zero standalone matches. Names in names.txt are candidate citations before deduplication. Neither the raw string counts nor the lexical index measure how often God is addressed.

## Did the traditional alphabet produce unusually many matches?

We fixed [three questions](plan.md) before scoring. We compared the ten short forms יהוה יה אל אלוה אלהים אדני שדי עליון אהיה אלה and then the full list. Each spelling counts once. Final letters have ordinary values. Each unordered pair can count once per question. We kept the gap of 26 fixed even when יהוה changed value.

| List | Relationship | Observed | Mean shuffled | Upper p | Mean within bands | Upper p |
|---|---|---:|---:|---:|---:|---:|
| Ten | Equal | 0 | 0.13 | 1 | 0.07 | 1 |
| Ten | Double | 1 | 0.14 | .1862 | 0.19 | .17175 |
| Ten | Gap 26 | 0 | 0.18 | 1 | 0.30 | 1 |
| Full | Equal | 25 | 19.73 | .2300 | 18.28 | .1022 |
| Full | Double | 19 | 20.44 | .52945 | 23.40 | .8123 |
| Full | Gap 26 | 53 | 37.55 | .13715 | 38.23 | .03605 |

The one double in the short list is אלוה at 42 and אהיה at 21. In the extended list the gap of 26 stands out only under the band shuffle. Its raw p of .03605 becomes .4326 after twelve comparisons. No result survives correction.

After the original analysis we added 60 expressions, including divine titles, family references and clauses naming God. This expanded analysis is exploratory. We retained the original scoring rules. The [seven other naming passages](bearers.tsv) concern an altar, king, city or place and are excluded from these tests. Some readings are disputed, including who bears the name in Genesis 33:20.

Each trial gives every occurrence of a letter the same new value across all expressions. One model permutes all 22 values. The other preserves the units, tens and hundreds groups. This keeps recurring words and shared letters together. Upper p is (1 + trials tying or exceeding the count) / 20,000. These models test the conventional assignments given our editorial choices. They cannot measure authorial intent or establish the likelihood of a particular interpretation.

## Reproduce

Use Python 3.9 and the [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/master/wlc) WLC XML files identified by [SHA-256](sources.tsv). Credit to the Westminster Leningrad Codex and Open Scriptures Hebrew Bible contributors. Morphology and derived data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We use direct verse word elements with written readings, remove points and segment separators and omit note readings. From this folder run

    python3 census.py /path/to/wlc
    python3 test_values.py

Compare [scores](scores.txt) in table order within each model. Columns give model, zero-based row, observed, simulated mean, exceedances including ties, raw p and adjusted p.
