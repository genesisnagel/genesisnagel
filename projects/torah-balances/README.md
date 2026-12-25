# Torah Balances

**Eleazar and “son of Aaron” both add up to 308.** The name and the description sit side by side in six verses of Numbers. Does seeing that equality six times make it unusual?

[Download the offline explorer](https://github.com/genesisnagel/genesisnagel/raw/refs/heads/main/projects/torah-balances/index.html) and open the saved HTML file in your browser. Enter **308** and step through the verses. Reset to see the most frequent pair. [View the source](index.html) or [browse all 94 recurrent pairs](repeated.tsv).

We searched all five books. **No recurring pair passed the planned whole-Torah test under either model.** A narrower follow-up produced a striking result for 308. The result depends on a choice we made after seeing the text.

## Two family descriptions

Gematria gives each Hebrew letter a numerical value. Add those values to compare groups of words.

| First word | Following words | Arithmetic | Where |
|---|---|---|---|
| אלעזר · Eleazar | בן אהרן · son of Aaron | 308 = 52 + 256 | Numbers 3:32, 4:16, 17:2, 25:7, 25:11, 26:1 |
| אחותך · your sister | בת אביך · daughter of your father | 435 = 402 + 33 | Leviticus 18:9 |

For Eleazar, the letters give 1 + 30 + 70 + 7 + 200. The next word gives 2 + 50 and Aaron gives 1 + 5 + 200 + 50. These are the only two qualifying equalities in the adjacent three-word follow-up with בן or בת in the middle. The middle-word rule also admits non-family uses, including age expressions. Verse numbers follow the Hebrew source.

The six appearances repeat the same name and relationship. Once that spelling balances, another occurrence of the same wording has to balance too. Treating them as six independent coincidences would exaggerate the evidence.

## The whole-Torah search

We compared **6,254,735** eligible pairs of word groups within 5,853 verses. There were 4,817 equalities by position.

| Book | Matches |
|---|---:|
| Genesis | 1,272 |
| Exodus | 1,005 |
| Leviticus | 753 |
| Numbers | 892 |
| Deuteronomy | 895 |

The [search plan](PLAN.md) was written before computing these five-book results, after [Genesis 1](../genesis-balances/) had been studied. It was recorded locally without outside preregistration.

1. Within each verse take two nonoverlapping runs of one to four consecutive words. Allow gaps. Exclude identical letter counts in any order. Count each positional pair once. Runs can cut across grammatical phrases.
2. For recurrence, require a multiword group on at least one side and exclude pairs sharing a word spelling. This leaves 3,444 occurrences and 3,143 distinct pairs. Preserve order inside each group and allow the two groups to switch sides. Count each pair at most once per verse. **94 pairs** occur in at least two verses.
3. Repeat the search 1,999 times per model. **W** randomly reorders the words inside each verse independently. **L** leaves the words exactly where they are and assigns the 22 values to letters in a random order, using one mapping throughout each trial.
4. Compare each score with the *highest* recurrence anywhere in each randomized Torah. This gives every rival pair a chance to win, including pairs absent from the original. The estimated search-adjusted p-value is (trials reaching the score + 1) / 2,000. We set a cutoff of 0.025 per model, splitting 0.05 between two comparisons, and required both models to flag a robust lead.

The leader was **ומעלה = כל יצא**, worth **151 = 50 + 101**. It occurs in 15 verses, 14 in Numbers 1 and one in Numbers 26. A rival reached at least 15 verses in 189 word shuffles and 1,009 alphabet shuffles. That gives **p = 0.095** and **p = 0.505**. Every lower score has at least as many rivals.

## What changes when we require adjacency?

These checks are **exploratory**. We chose them after noticing the examples. Each row accounts for all rivals within its own rule. The numbers do not correct for choosing the rule itself.

| Follow-up rule | Score checked | W trials reaching it | L trials reaching it |
|---|---:|---:|---:|
| Require adjacent groups, any allowed lengths | 14 for the 151 pair | 0 / 1,999 | 394 / 1,999 |
| One word immediately followed by בן or בת and one further word | 6 for Eleazar | 0 / 1,999 | 25 / 1,999 |
| Same three-word shape, allow any middle word | 6 for Eleazar | 1 / 1,999 | 645 / 1,999 |

The narrow Eleazar comparison gives **p = 0.0005** for W and **p = 0.013** for L. Under the broader three-word rule the alphabet result becomes **p = 0.323**. Only eight eligible distinct triples with בן or בת in the middle even occur in six or more verses. Limiting the rivals makes a large difference. Zero observed exceedances gives a simulation floor of 0.0005, never a probability of zero.

Word shuffles break grammar and repeated formulas. Alphabet shuffles preserve those features but assume the letter values are interchangeable. Neither model simulates a Hebrew author. These results measure recurrence under specified comparisons. They cannot establish intention or give the probability that a particular equality was designed.

## Audit the findings

* [Every positional match](matches.tsv) gives one-based inclusive word positions from the right. The final column marks eligibility for the planned recurrence analysis.
* [Repeated pairs](repeated.tsv) gives scores, adjusted comparisons and every verse reference. [The complete Hebrew input](torah.tsv) has 79,982 words and 304,850 consonantal letters.
* [Simulation output](trials.csv) has no header. Columns are model (O for observed, W or L), trial, largest planned score, eligible matching positions for recurrence, largest adjacent score, largest restricted three-word score and largest unrestricted three-word score. The last three columns are exploratory.
* [Python checks](test_scan.py) enumerate endpoints separately, verify letter values and source landmarks, reconstruct recurrence scores and recompute the planned tail counts.

From this folder in a checkout of the portfolio, use Python 3.10+ and a C++17 compiler. The Python report reuses the sibling Genesis Balances module. The C++ program expects only the integer stream generated by prepare.py.

```sh
python3 -B -m unittest -v
c++ -O3 -std=c++17 scan.cpp -o scan
python3 prepare.py | ./scan > rebuilt.csv
diff trials.csv rebuilt.csv
python3 -B report.py
```

The last command regenerates matches.tsv, repeated.tsv and index.html from the data and explorer.template. The simulation uses mt19937 and Fisher–Yates with rejection of the short residue interval. Seeds appear in the plan. The C++ scan groups runs by sum, verifies disjoint locations and exact normalized letter counts, and records verse counts for exact word sequences. The Python report computes observed scores separately.

### Edition and provenance

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. We used the [public-domain Westminster Leningrad Codex text](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/LICENSE.md) from [this revision](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc). Download Gen.xml, Exod.xml, Lev.xml, Num.xml and Deut.xml into one folder. Run `python3 prepare.py path/to/folder | diff torah.tsv -` to check the pinned hashes and text.

Each direct verse-level w element supplies one written word, including ketiv. Exclude notes, alternate readings and annotations. Retain letters א through ת, including nested enlarged letters. Join slash-separated parts. Words joined by maqaf remain separate. An initial extraction missed letters in three verses with nested formatting. We corrected Leviticus 11:42, Numbers 27:5 and Deuteronomy 6:4 and rebuilt everything before publication. This reduced the match count by one. Different editions and tokenization can change the results.

Standard values run from 1 to 9, then 10 to 90 by tens, then 100 to 400 by hundreds. Final forms ך ם ן ף ץ use כ מ נ פ צ for arithmetic and letter counts. Exact word identity preserves spelling.

### Original contribution and limits

Existing resources include [Kesher's phrase search](https://www.keshergematria.com/en) and numerical tables for [Numbers 25:11](https://www.biblewheel.com/GR/GR_Database.php?bnum=4&cnum=25&vnum=11) and [Leviticus 18:9](https://www.biblewheel.com/GR/GR_Database.php?bnum=3&cnum=18&vnum=9). The contribution here is the reproducible five-book recurrence census, paired whole-search comparisons and demonstration of how the choice of rivals changes the 308 result. We cannot establish priority for individual equalities.

23 December 2026 · A human contributor requested the investigation. Nova Nagel, an AI assistant, designed and implemented this extension, analyzed the results and tested the explorer. The earlier project's contributors are credited in [Genesis Balances](../genesis-balances/). Separate code checks share the same author. External replication remains open.
