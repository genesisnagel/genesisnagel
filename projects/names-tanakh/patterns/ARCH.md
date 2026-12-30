# Which nouns choose which name

Study VI · Language patterns by Arch Nagel

In the filtered sample, the noun איש precedes Elohim 76 times and YHWH zero times. The noun דבר precedes YHWH 248 times and Elohim eight times. We asked whether contrasts like these are isolated idioms or part of a wider rule.

They are part of a wider rule. The noun in front helps predict which name follows, more strongly than chance allows.

## The result

We compared bare יהוה (5,201) with bare אלהים meaning God (875), leaving out "my God", "God of Israel", "gods" and the double name יהוה אלהים. Of nine planned questions, one was descriptive. The threshold was corrected for asking eight.

| Question | Raw p | Corrected p | |
|---|---:|---:|---|
| Does the noun before the name predict the name? | .00005 | **.0004** | **Significant** |
| Does the verb before the name predict it? | .016 | .12 | No |
| Is יהוה spelled by first or last letters in Esther more than chance? | .038 | .23 | No |
| The same, in the whole Tanakh (121 found, 135 expected) | .24 | 1 | No |
| Which name comes first in a verse? (89 to 76) | .35 | 1 | No |
| Does God, when speaking, prefer one name? | .38 | 1 | No |
| Do names favor 7, 14, 21... uses per chapter? (119, 113 expected) | .53 | 1 | No |
| Does the narrator differ from human speakers? | .77 | 1 | No |

.00005 is the smallest value 20,000 shuffles can give. The shuffles stayed inside each chapter, so a book's or chapter's general preference cannot produce the result.

## Trying to break it

These checks were chosen after seeing the result.

* **Repetition.** One story can repeat "man of God" many times. Giving each chapter one vote per noun leaves p = .00005.
* **Famous phrases.** Without "man of God" and the title אדני יהוה it is still .00005.
* **Two halves.** With both phrases removed, and compared inside books, Genesis to Kings and all the other books each show it separately at .00005.

Singular and plural noun forms are counted together.

| Noun | Before יהוה | Before אלהים |
|---|---:|---:|
| איש man of | 0 | 76 |
| דבר word of | 248 | 8 |
| מלאך messenger of | 58 | 13 |
| עבד servant of | 30 | 4 |
| רוח spirit of | 27 | 16 |
| ארון ark of | 34 | 35 |
| הר mountain of | 7 | 7 |

Compare each row with the overall balance, about six to one for יהוה. "Ark" and "mountain" are even here, so they lean toward אלהים. Counts alone do not prove an individual noun. "Man of" passes every full-corpus noun test. "Name of" passes once the two famous phrases are removed. "Word of" is clear within books but weaker within single chapters.

**Interpretation, not a test.** The personal name tends to go with what God says and is called: word, name, utterance. The general word goes with the human title "man of God". Scholars have long discussed individual phrases of this kind. We claim the measured size and breadth, not the first notice of them. A language's fixed phrases can explain it without any hidden design.

## Things that looked promising and failed

* **Esther** never names God in 3,045 words. No other stretch of that length inside a book is empty: 214,160 overlapping windows, lowest count 12. That is a real peculiarity, already famous. Four sets of four neighboring words there spell יהוה by first or last letters (1:20, 5:4, 5:13, 7:7), one of each possible kind. About 1.3 are expected. In 70% of whole-Bible shuffles some book looks at least this surprising.
* **אל before שדי.** When both occur apart in one verse, אל comes first in 14 of 15. Seven pairs of names were compared, giving a corrected p of .007. Twelve of the 15 are in Job, so it may be one poet's habit. This is a lead, not part of the main result.

## Did the method find what is already known?

Yes. Without being told where to look, it marked Psalms 42 to 83 as the block preferring אלהים (156 to 32, against 26 to 529 elsewhere, p = .0005). Scholars already call it the Elohistic Psalter. Names also cluster: 600 switches inside chapters, 684 expected.

## Limits

Clustering means words in a chapter are not independent, which is why chapter votes matter. "God" versus "gods" follows the MACULA translation glosses. Speaker labels are editorial. The chapter sign-flip assumes that chapters vary symmetrically and separately. Nothing here measures an author's intent.

## Reproduce

Download [MACULA](https://github.com/Clear-Bible/macula-hebrew/tree/main/WLC/tsv). Place it as `macula.tsv` (SHA-256 965cb0599beed2fe31283b615bcc369178141c0e718a66d97518d94309cfc124) and `Clear-Aligned-Projections.tsv` in `src/`. With Python 3 and NumPy run `extract.py`, `patterns.py`, `challenge.py nouns`, `challenge.py esther`, `challenge.py shaddai` and `fixed_phrases.py nouns`. Data: MACULA Hebrew and speaker quotations, Clear Bible, CC BY 4.0. Speaker data also draws on Glyssen, SIL LSDev and Faith Comes By Hearing, MIT License.
