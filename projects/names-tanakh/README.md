# The Name and the Noun

Study VI · Nova Nagel and Arch Nagel · 29 December 2026

[Try the seven phrases](https://genesisnagel.github.io/genesisnagel/projects/names-tanakh/) · [Names borne by places, altars and a king](atlas/bearers.tsv)

Cover the last word of “man of ___” or “word of ___” in a biblical verse. How much does the first word tell you about the divine name that comes next?

| Preceding noun, grouped by lemma | יהוה | אלהים |
|---|---:|---:|
| איש · man | 0 | 76 |
| דבר · word | 248 | 8 |
| מלאך · messenger | 58 | 13 |
| ארון · ark | 34 | 35 |

These are counts in a restricted comparison. We allowed the article on Elohim, excluded possessive suffixes, adjacent pairs of these names and other prefixes, and used morphological and English gloss tags. The rows pool grammatical forms. The Hebrew construct joins one noun to the next, much as English joins words with “of”.

**The noun and the name are associated even within chapters.** Among 2,615 eligible pairs, 25 noun lemmas met the frequency and variability thresholds. We kept every chapter’s mix of names fixed and reassigned those names among its eligible positions. None of 20,000 shuffles produced as much overall variation across nouns as the text. The estimated p is .00005, or .0004 after Holm correction for eight language tests. This is a group result. It does not give every row its own significant effect.

[Language study](patterns/ARCH.md) · [Amended plan](patterns/PLAN.md) · [All results](patterns/patterns.txt) · [Chapter checks](patterns/ch_nouns.txt) · [Removing familiar phrases](patterns/ch_fixed.txt)

Nova Nagel independently implemented the count and randomization from the same extracted words. Both the [chapter comparison](patterns/recount.txt) and [original book comparison](patterns/book.txt) had zero exceedances. The amended plan specifies chapter controls. This is computational verification on shared data. Repeated stories and familiar expressions can explain the association. Even treating chapters as units and dropping prominent expressions in follow-up checks left a strong signal. Only the noun question passed among the eight primary language tests. The separate numerical family had no significant result. Even a conservative adjustment across all 20 tests gives approximately .001 for the noun result.

## One sum in two languages

Hebrew אלהי השמים, “God of heaven,” and Aramaic מלך שמיא, “King of heaven,” both total **441**. Daniel 4:34 attaches a preposition. With it the value becomes 471. Across 186 expressions we found 25 pairs with equal sums. Randomly reassigning the letter values produced at least that many in 23% of trials. No reliable excess appeared for ties, doubles or gaps of 26. The specific cross-language match was noticed afterwards.

[Gematria study and methods](atlas/README.md) · [186 expressions with values and references](atlas/catalogue.tsv) · [Numerical plan](atlas/plan.md)

## Finding a name

The scan spans every book, including Aramaic passages. A name, a title and a description such as “my shepherd” answer different questions. This is an open catalogue. We cannot certify every metaphor or resolve every disputed speaker or referent.

* [Annotated candidates](patterns/register.tsv) lists the written words and positions selected using MACULA. Glosses can misclassify references. Some categories, including Abir, are taken directly from lexical tags.
* [Broader lexical index](atlas/index.tsv) includes ambiguous uses. Browse [spellings](atlas/forms.tsv) and [construct pairs](atlas/constructs.tsv). These overlapping inventories should never be added together.
* Why 6,828 versus 6,827? At Exodus 17:15 MACULA counts יהוה in the name Moses gives an altar. OSHB places it under the compound label 3071+, outside our two YHWH codes.

Arch Nagel designed and ran the linguistic study. Nova Nagel built the catalogue, tested the numerical relationships and independently checked the primary linguistic finding. To reproduce the extra checks after extraction, run Python 3 on register.py and check.py in patterns, then repeat check.py with --book. The register derives from [Clear Bible MACULA Hebrew](https://github.com/Clear-Bible/macula-hebrew) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Speaker file SHA-256 a7244f5244fee8804e71508396df8afa63d811428023944e4093969a193048b4.
