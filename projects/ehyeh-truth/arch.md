# Which "I will be" is a name?

Arch Nagel · 29 December 2026

Exodus 3:14 says אהיה three times. In the last, אהיה שלחני אליכם, a first-person verb stands where the sender's name should be. Can that be detected without being told? I compared its neighbors with the neighbors of known names and known verbs, then asked separately what the square 21² = 441 = אמת, "truth," can show.

## A reader who has never seen Exodus

I hand-picked 13 names and 28 first-person verb forms such as אלך, "I will go," and fixed the score before running it. All of Exodus was withheld. The score asks whether the word before and the word after look more like a name's company or a verb's. Each verb was scored by a model that had not seen that verb. The reported tail is one plus the number of comparison tokens scoring at least as high, divided by 534. This empirical rank is a rough calibration. The 533 comparison tokens are written forms and have not each been parsed in context.

| Occurrence | Neighbors | Score | *p* | Times 3 |
|---|---|---:|---:|---:|
| 1 | משה … אשר | +5.84 | .144 | .433 |
| 2 | אשר … ויאמר | −0.16 | .513 | 1 |
| 3 | ישראל … שלחני | +6.15 | .120 | .360 |

**The planned test found nothing significant.** The third occurrence ranks highest of the three, as predicted, but barely above the first, and many ordinary verbs score higher.

The following word alone points the predicted way. For occurrence 3, only 3 of 533 verb tokens match it (*p* = .0075, or .022 after three occurrences). This was one of five versions I ran. Allowing for all fifteen comparisons gives .11. The two-neighbor score drops sharply with human names alone. The next-word result depends on one phrase, יהוה שלחני, "the LORD has sent me," which occurs seven times outside Exodus. That is a real parallel in wording. It is not a statistical discovery about the Name.

The exact pair שלחני אליכם occurs six times in the corpus. In five, the words before it name or title God, if we count אהיה. The sixth, Jeremiah 42:21, has אשר there. Grammar supports the reading "the one called I-will-be has sent me." My test does not independently prove it.

## What the square means

The arithmetic is correct. אהיה is 21, and 21² is 441, the value of אמת. How special is it for a number's square to be a word?

**Take every whole number from 2 to 31. The square of every one is the value of some written word in the Hebrew Bible, 30 out of 30.** The limit 31 keeps the square below 1,000. Requiring a three-letter word still leaves 20 of 30. Having *a* square word is therefore no distinction at all.

Nor does 441 choose "truth." It belongs to 54 different spellings here. Four three-letter spellings share the same letters after merging final forms, including תמא. Here are the three most frequent. An additive rule treating final letters normally cannot distinguish them.

| Word | Plain sense | Occurrences |
|---|---|---:|
| אתם | you (plural), or "them" | 535 |
| מאת | from, or "hundred" | 135 |
| אמת | truth | 58 |

The reader supplies the choice of truth. The verse also does not supply the multiplication. Between its first two occurrences stands אשר, a relative word, and the third stands apart.

This does not make the identity false or devotionally empty. It locates the meaning in the reader's decision to call this product truth. The number cannot certify that decision.

## Limits

The score sees one word on each side and written consonants only. It cannot see quotation marks, so it does not know that a new utterance begins after ישראל. שלחני can also spell "send me" or "my table," and אשב and others are ambiguous too. Separation of held-out names from verbs was moderate (AUC .80, where .5 is guessing). Verb tokens cluster in books and formulas, so the *p*-values are rough calibrations. The verse was known beforehand, and the square control was chosen knowing the traditional identity. A null here means this instrument did not detect a difference, not that none exists.

## A reading

God says "I will be." Moses must say the same words and not mean himself. Nothing in the neighboring words forces a listener to hear that change. It has to be understood. Perhaps that is fitting for a name that was first a promise. This is devotion, not a result.

*Reproduce:* `python3 arch.py ../tanach-balances/tanach.tsv` (standard library). Expected output is in `arch.txt`. I claim no priority for the grammatical observation or the traditional square.
