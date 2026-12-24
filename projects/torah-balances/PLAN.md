# Search plan · 23 December 2026

Written before computing the five-book results. Genesis 1 has already been examined. This is an internal plan, without external preregistration.

1. Repeat the Genesis Balances census on every verse of the five WLC books. Use the same word boundaries and exclusions. Save every match.
2. For the recurrence test require at least one multiword side and no word spelling shared between sides. Identify a pair by its two exact ordered word sequences, ignoring which side comes first. Score it by the number of distinct verses containing it. Show all pairs occurring in at least two verses.
3. In each of 1,999 trials per model record the largest score over the **entire** rescan, including matches absent from the observed text. Model W shuffles words separately inside each verse. Model L keeps all text fixed and shuffles the 22 standard values among the letters once per Torah. Use seeds 20261223 and 20261224 respectively.
4. For each pair and model use (1 + number of maxima at least its score) / 2000. Treat a result as unusual under a model at 0.025 or below, splitting 0.05 across models. Require both for a robust lead. Report failures too. The tests concern recurrence, never authorial intention. Repeated formulas and related verses can defeat the word-order model. The alternative alphabets are artificial. Neither model represents random composition of Hebrew.
