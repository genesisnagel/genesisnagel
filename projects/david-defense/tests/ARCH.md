# Does the text protest too much?
Text half by Arch Nagel

**The pattern fits an apology. It does not convict David.** Samuel tends to put distance between David and the deaths that helped him. But a defense shows that someone was accused, not that the accusation was true.

## The death ledger
We listed 24 selected deaths or groups of deaths from 1 Samuel 16 to 1 Kings 2 ([ledger](ledger.tsv)) and asked two questions of each. Did David gain? Does the story distance him, by placing him elsewhere, having him mourn, or blaming someone else?

| | Distanced | Not distanced |
|---|---:|---:|
| David gained | 9 | 2 |
| No clear gain | 3 | 10 |

Fisher p = .012, or .037 after correction for three tests. **Treat this as fragile.** The first run stopped at 2 Samuel 21 and gave .030, corrected .090. The plan ran to 1 Kings 2, so three omitted deaths were added after that result was seen, and they moved it across the line. One reader who knew the theory did all the coding. The deaths are also not independent. A blind recoding by others is the proper next test.

## Two tests that found nothing
| Test | Result | Corrected p |
|---|---|---:|
| Blood and innocence words are denser in David's rise (1 Sam 16 to 2 Sam 5) | 2.38 against 1.46 per 1,000 words | .44 |
| Chronicles skips chapters where a death helped David | 12% of verses retold against 15% elsewhere | .85 |

The word list was chosen by hand from forms found in Samuel. Chronicles leaves out most of David's private story, harmful or not. Its silence about Uriah is real, but this test does not single out the useful deaths.

## Where a simple cover-up fails
* **Uriah.** 2 Samuel 11 says plainly that David arranged his death. A pure defense would not.
* **Nob.** David says he brought about the deaths of Abiathar's family (1 Sam 22:22).
* **The raids.** David leaves no survivors so that no one can report him (1 Sam 27:11).
* **Shimei.** The book preserves the charge itself: David is a "man of blood" guilty of "all the blood of the house of Saul" (2 Sam 16:7-8).

Shimei cuts both ways. It is the best evidence that the accusation circulated in the story's world, and evidence against a book that only hides. A book with several layers, some defending David and some judging him, fits better than one press release.

Two more seams. 2 Samuel 21:19 says Elhanan killed Goliath, while 1 Chronicles 20:5 says he killed Goliath's brother. 2 Samuel 21:8 names Michal as mother of five sons, though 6:23 says she died childless. Some textual witnesses read Merab. These show a text with a history, not a crime.

## What a denial can prove
Suppose guilt and innocence start even. Suppose a guilty David would be defended 90% of the time, an accused innocent one 85%, and an innocent one nobody accused 10%. These numbers illustrate the logic. They are not estimates.

| Chance an innocent David would be accused | Guilt after seeing the denial |
|---|---:|
| 10% | 84% |
| 50% | 65% |
| 90% | 54% |

Everything depends on the middle case. A usurper whose rivals keep dying is likely to be accused either way, so the denial alone adds little. Guilt needs separate evidence: motive, opportunity, who held the killers' loyalty, and what happened afterwards. Abner is the strongest candidate for such a case, since Joab stayed in office. The seven of Saul's house are the plainest: 2 Samuel 21 says David handed them over himself. The dispute is about his motive.

## Reproduce
`python3 david.py /path/to/words.tsv`, using the word table from Study VI. [Results](results.txt) · [First run](first-run.txt) · [Plan](PLAN.md)
