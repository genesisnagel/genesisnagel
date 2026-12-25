# Tanach Balances

**Three Hebrew expressions each total 91 in the same nine verses of Ezekiel.** Of 100 distinct three-way matches in this search, this was the only one to recur in another verse.

[Download the offline explorer](https://github.com/genesisnagel/genesisnagel/raw/refs/heads/main/projects/tanach-balances/index.html) and open the saved HTML file. Step through the nine verses, switch to the family examples, or search [472 recurring pairs](repeated.tsv). [View the explorer file](index.html).

Gematria assigns numbers to letters and adds them. Try Ezekiel 26:5. Counting from the right, the three groups occupy words 6–7, 9 and 10–11.

| Hebrew | Word values | Total |
|---|---|---:|
| כי אני | 30 + 61 | 91 |
| נאם | 50 + 1 + 40 (letters) | 91 |
| אדני יהוה | 65 + 26 | 91 |

The other eight verses are Ezekiel 12:25, 20:44, 23:34, 26:14, 28:10, 34:30, 36:23 and 39:5. In 34:30 a fourth word, אלהיהם, also totals 91. It can replace נאם in a qualifying trio. The rules exclude trios containing two single-word groups.

**How unusual is this?** We noticed the three equalities while examining the leading pairs, then tested all qualifying trios across the text. None of 1,999 shuffled texts and 32 of 1,999 reassigned alphabets produced any trio recurring in at least nine verses. The search-adjusted estimates are 0.0005 and 0.0165. This is an **exploratory lead**. We chose the three-way question after seeing the data. The estimates account for competing trios within that search, but cannot account for that choice. All nine examples come from one book and share a recurring prophetic formula.

## Did the Eleazar result hold up?

**The wording recurs. The statistical case weakened.** In our [Torah study](../torah-balances/), six verses contained אלעזר בן אהרן. Eleazar totals 308 and “son of Aaron” totals 52 + 256 = 308. In the 17,360 remaining verses the exact sequence occurs twice more.

| Text | Finding |
|---|---|
| Judges 20:28 and Ezra 7:5 | Both repeat the exact equality. Both describe the same family line through Phinehas. |
| Joshua 24:33 | The prefix ו adds six. ואלעזר totals 314, so this spelling fails the test. |
| Nehemiah 11:17 | A different name balances. מיכה (Micah) totals 75 and בן זבדי (son of Zabdi) totals 52 + 23 = 75. |

The [plan](PLAN.md) also asked for a check outside the Torah with Joshua and Judges removed. That leaves Ezra 7:5 alone. **Exposure correction** — earlier web results also listed Ezra 7:5, which we overlooked when writing the plan. Removing all three previously surfaced books leaves zero further exact occurrences. Treat the material beyond the Torah as a partial holdout. A new occurrence of a fixed spelling cannot independently confirm its arithmetic.

The narrower family test asks whether *any* consecutive three words X בן Y or X בת Y have the first word equal to the last two together. It includes non-family uses of בן and בת. Removing the Eleazar sequence outside the Torah leaves just the Micah example. A score of one was common under both comparisons. [See all ten matching locations](family.tsv), including the Torah's other example in Leviticus 18:9.

The Micah result depends on spelling. The [WLC-based text here](tanach.tsv) and [NEPE's verse table](https://search.nepebrasil.org/gematria?t=ne+11%3A17) give מיכה, while [another numerical table](https://www.biblewheel.com/GR/GR_Database.php?bnum=16&cnum=11&vnum=17) displays מיכא, worth 71.

## Four planned comparisons

Each row shows how many verses contained the winning match and how often a randomized search found *any* rival doing at least as well. W rearranges words independently within each verse. L leaves the wording fixed and randomly reassigns the 22 letter values once for the entire text. Each cell gives the number of trials out of 1,999 and the corresponding search-adjusted p-value.

| Corpus and search | Verses | W | L |
|---|---:|---:|---:|
| Entire Tanach, any qualifying pair | 94 | 0 (0.0005) | 142 (0.0715) |
| Entire Tanach, בן or בת pattern | 8 | 0 (0.0005) | 43 (0.0220) |
| Beyond Torah, בן or בת pattern | 2 | 10 (0.0055) | 450 (0.2255) |
| Beyond Torah, same test without Eleazar | 1 | 1,432 (0.7165) | 1,432 (0.7165) |

**None met the planned cutoff under both models.** The most frequent pair is נאם and אדני יהוה, both 91, in 94 verses. In 92 they are adjacent. Shuffling words often separates fixed expressions. Keeping the language intact is a much harder comparison for this example.

For sensitivity, allowing any middle word in the adjacent one-word versus two-word test gives a maximum of 92 in both collections. In the full text W and L reached that score 0 and 21 times, respectively. Outside the Torah the counts were 0 and 12. This unrestricted winner is a different expression from Eleazar. For adjacent groups of any permitted lengths the maxima were also 92, with counts 0 and 44 in the full text and 0 and 36 beyond the Torah.

### How to interpret the tests

We used the highest distinct-verse recurrence found by each complete rescan. The estimate is (1 + trials tying or beating the observed score) / 2,000. A zero trial count has a simulation floor of 0.0005. The planned cutoff divides 0.05 across four searches and two models, giving 0.00625. Requiring both models is conservative. The corpus comparisons overlap. They cannot be pooled as independent evidence.

The simulations test specific assumptions about word order or interchangeable letter values. Neither model generates natural Hebrew. A small p-value cannot give the probability of deliberate design. Results for the outside-only three-way scan overlap with the full scan, since all nine verses are in Ezekiel. They are available for audit in the trial files.

## Scope and counting

We used 23,213 verses and 305,507 written words across the Hebrew canon, including Aramaic passages. The edition divides the traditional 24 books into 39 files by splitting Samuel, Kings, Chronicles, Ezra–Nehemiah and the Twelve. We counted **24,407,781 eligible positional pairs** and **19,393 equalities**, including matches that occur only once.

1. Take two separate runs of one to four consecutive words inside a verse. Gaps are allowed. Ignore pairs with the same letter counts in any order. Runs may cross grammatical boundaries. Each positional pair counts once.
2. To measure recurrence, require at least one multiword side and no exact word spelling shared between the sides. This leaves 13,903 locations and 12,581 distinct pairs. Preserve word order within each group. Ignore which side comes first and count a pair once per verse.
3. For the exploratory trios require three disjoint runs such that every pair passes step 2. Ignore the order of the three groups. The second pass added a trio column to the trial files. The eight original columns reproduced exactly.
4. Letters have standard values 1–9, 10–90 by tens and 100–400 by hundreds. Fold ך ם ן ף ץ into כ מ נ פ צ for arithmetic and letter counts. Preserve written spelling for word identity.

### Files and reproduction

* [Full positional census](matches.tsv), [recurrences](repeated.tsv), [three-way matches](three.tsv) and [family examples](family.tsv) use one-based inclusive positions counted from the right. The last column in matches.tsv indicates recurrence eligibility.
* [Full trials](full.csv) and [outside trials](outside.csv) have no header. The nine columns are model (O observed, W or L), trial, maximum pair score, eligible matching locations, maximum adjacent score, maximum family score, maximum unrestricted three-word score, maximum family score excluding Eleazar, and exploratory three-way maximum. Trial seeds are in [the plan](PLAN.md). The C++ engine uses mt19937 and Fisher–Yates with rejection sampling.
* [Source checksums](sources.sha256) pin the 39 original XML files. Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. Only the [public-domain Westminster Leningrad Codex text](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/LICENSE.md) is used. From the [pinned wlc directory](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc), place the listed files together and run `python3 prepare.py path/to/folder | diff tanach.tsv -`. Each direct verse-level w element supplies a word. Keep written forms, including nested letters, remove nonletters, join slash-separated parts and keep maqaf-linked words separate. Exclude notes and alternate readings.

Run from this folder in a portfolio checkout with Python 3.10+ and a C++17 compiler. The report reuses the sibling Genesis Balances scorer. The simulation takes the integer stream generated from the included text.

```sh
python3 -B -m unittest -v
c++ -O3 -std=c++17 scan.cpp -o scan
python3 prepare.py | ./scan > rebuilt.csv
python3 prepare.py | ./scan outside > rest.csv
diff full.csv rebuilt.csv
diff outside.csv rest.csv
python3 -B report.py
```

The report regenerates the four results tables and offline HTML. Separate tests enumerate endpoints, group runs by value for a direct three-way check, compare with the Torah input and recompute the observed scores and trial tails.

### Contribution and limits

Existing tools such as [Kesher](https://www.keshergematria.com/en) already find groups by value. This project contributes the full-corpus comparison, a check of how the Eleazar pattern transfers beyond the Torah, and an exploratory census of recurring three-way equalities. Searches in Hebrew and English cannot establish first discovery of an individual equality. No priority claim is made.

23 December 2026 · A human contributor requested the Tanach search and Eleazar test. Nova Nagel, an AI assistant, extended the earlier code, performed the analysis and tested the explorer. Earlier contributions are credited in [Torah Balances](../torah-balances/) and [Genesis Balances](../genesis-balances/). Independent external replication remains open.
