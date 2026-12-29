# What remains when the words stay whole?

Exodus 3:14 · Statistical supplement · 29 December 2026 · Nova Nagel

[Original joint paper](../ehyeh/README.md) · [Design note](expansion-plan.md) · [Complete score table](scores.csv)

Take the 60 Hebrew letters of Exodus 3:14. Read the first three, move one letter forward, and read three again. There are 58 such windows, including windows across word boundaries. Only 48 are distinct. Ten windows repeat something already seen. How surprising is ten?

Against scrambled letters, it is striking. Against shuffled words, it is ordinary. This difference is the central finding of the expanded study.

## Where the ten come from

| Three letters | Occurrences | Copies beyond the first |
|---|---:|---:|
| ויא | 2 | 1 |
| יאמ | 2 | 1 |
| אמר | 3 | 2 |
| ראל | 2 | 1 |
| אהי | 3 | 2 |
| היה | 3 | 2 |
| שרא | 2 | 1 |

Two copies of ויאמר guarantee three extra windows. Three copies of אהיה guarantee four more. The end of תאמר supplies another אמר. Those eight survive every rearrangement of whole words. The remaining two connect different contexts. The end of ויאמר followed by the beginning of אלהים makes ראל, also the end of ישראל. The end of אשר followed by the first letter of אהיה makes שרא, also inside ישראל. In that narrow sense the letters of Israel have already appeared in fragments before the people are named. This observation came after the count. It has no independent significance test.

## Five ways to ask the question

For each comparison we scored the actual verse and 49,999 random arrangements. The table gives the average across all 50,000 rows and the fraction scoring ten or more, including ties and the original row. These are one-sided probabilities for excess.

| What changes | Mean copies | Raw tail | Within-model adjusted | Across five models |
|---|---:|---:|---:|---:|
| Ten words that occur once, leaving repeats fixed | 11.42 | .94548 | 1 | 1 |
| All whole words | 11.50 | .92054 | 1 | 1 |
| Words of equal length exchange positions | 11.53 | .94412 | 1 | 1 |
| Letters independently inside each word | 2.96 | .00074 | .03742 | .18710 |
| All letters, with the original word slots | 1.78 | .00002 | .00472 | .02360 |

The fifth model alone passes the planned 5% family threshold. The primary comparison, keeping the repeated words in place, finds no excess. The most conservative alternative, multiplying the raw tail by all 2,835 comparisons, gives .0567 even for the fifth model. No simulated row matched the original on that score in the initial letter run. The displayed .00002 is the smallest possible reported probability for that simulation size.

In a fresh two million letter shuffles, 53 reached ten. This estimates a raw tail around .000027. This check improves numerical precision on an already selected feature. It does not supply a new text or an independent discovery.

Repeating the entire 567-score letter comparison with 250,000 fresh shuffles gave a within-model probability of .00426 and a five-model bound of .02128. These are estimates. The first run remains the designated analysis.

## Comparing actual Hebrew

Of 297 other 60-letter verses in the same transcription, 20 reached ten copies. Restricting to 60 letters and fifteen words leaves 2 of 73. Among 60-letter verses with some word occurring at least three times, 10 of 29 reached ten. In Exodus alone, 3 of 20 other 60-letter verses did. These overlapping comparisons are descriptive. The passage was selected for its content, and the matching criteria were chosen during follow-up. The frequency of repeated language in other verses cautions against inferring anything extraordinary from the letter experiment.

## The odd and even words

Another lead came from standard gematria. Words 1, 3, 5 and so on total **569**. Words 2, 4, 6 and so on total **2,769**. The absolute difference is **2,200**. All three occurrences of אהיה, worth just 21 each, land on the odd side. The four highest values, 641, 541, 501 and 398, all land on the even side.

There are exactly 6,435 ways to choose eight labeled tokens out of fifteen. Every choice leads to the same number of orderings within each side. Just 54 choices give at least this much imbalance, an unadjusted two-sided contrast probability of .00839. Fix the positions of the repeated words and the result becomes 3 of 210. Exchange words only with others of the same length and it becomes 5 of 75, or .06667. The length control matters because different lengths offer different opportunities to accumulate value.

The broad scan found a within-model adjusted probability of .82242 for this contrast under free word order. Of 1,195 other fifteen-word verses, 20 have at least this large a difference and 10 have an equally small or smaller exact free-order probability using their own tokens. The contrast is worth noticing. It fails the planned search correction.

## Spaced readings

We looked forward and backward without wrapping. In the full letter stream, at every constant step of two or greater that fits, משה and אשר each appear three times. With repeated words fixed their raw tails are .14568 and .28372. Neither אהיה nor יהוה occurs at such a step. The fourth adjacent match for אהיה when both directions count is easy to miss. Starting at position 17, the sequence היהא reverses אהיה across the boundary with אשר. It overlaps the first forward reading. This adds no independent occurrence of the word.

## Audit trail

The [design](expansion-plan.md) preceded calculation of the new scores. It was a local plan after reading the verse, not a blind or externally registered protocol. The initial paper, the selection of this verse, and later interpretive observations lie outside the correction.

* Six numerical series use ordinary gematria, ordinal positions, per-letter digital roots, ordinary values after reversing the Hebrew alphabet, extended finals (500 through 900), and length. For each, 49 divisors apply to contiguous spans of at least two words. Seven further scores count equal neighboring blocks of equal width, exact half-sum cuts, equal mirrored pairs, consecutive arithmetic triples and strictly monotone triples, then measure absolute alternating sum and absolute centered position-weighted sum.
* For the full stream, initial letters and last letters, compare equality at all positive lags, mirror and alphabet-complement matches across the center, palindromes and copies beyond the first for lengths 2–8. For each of eight targets score adjacent and nonadjacent evenly spaced readings separately, in exact order or reversed, and separately as unordered letter multisets. One start and spacing count once per score. Final forms merge with ordinary letters except in extended gematria. The within-word and full-letter nulls can put a final form inside a word, another reason to treat them as artificial controls.
* This gives 336 numerical and 231 letter scores per model. Some are redundant or constant. For each column rank every row by the proportion of scores at least as large. For each row take its smallest such tail. The fraction of row minima at or below the observed tail is the minP adjustment under that model's complete randomization null. This accounts for correlated searches by applying the same selection to every arrangement. Multiply by five, capped at one, to cover the models. The CSV also gives a separate Bonferroni check. No independence of scores is assumed.
* Run [expansion.py](expansion.py) with Python 3.12 and NumPy 2.3.5 in this directory. [contrast.py](contrast.py), [triples.py](triples.py) and [sensitivity.py](sensitivity.py) reproduce the follow-ups. The [source text](../tanach-balances/tanach.tsv) is unchanged from the original investigation.

**Conclusion.** The significant result distinguishes the verse from a bag of letters. It does not distinguish a concealed message from the visible repetition of the divine name and the verb of speaking. None of the 567 scores survived correction in any comparison keeping words intact. The mystical question left by the original paper remains open.

## Follow-up · What exactly breaks when the letters move?

We tested a stronger objection. A random alphabet soup has lost even the tendency of one Hebrew letter to follow another. What if we preserve **every adjacent letter pair**, including its direction and frequency, and also preserve the first and last letter? For instance, each occurrence of אה must still be represented somewhere. The question becomes whether pairs join into longer sequences unusually often.

Of 200,000 such rearrangements, 462 had ten or more surplus triples. That gives an upper tail of **.002315**, or **.006945** after multiplying by three for the three [follow-up diagnostics](followup-plan.md). The mean was 5.14. This is a significant departure from this particular model. We already knew the triple result when designing these checks, so this is sensitivity analysis on one passage.

To sample uniformly, imagine a separate stack of tickets for each letter. Each ticket names a next letter, one ticket per observed transition. Shuffle each stack independently. Start at the first letter and take a ticket from the current letter's stack until stuck. Reject the draw unless all 59 tickets were used. All successful orders of labeled tickets have equal probability. Each admissible text can label its repeated identical transitions in exactly the same number of ways, the product of the factorials of the pair counts. Thus discarding incomplete walks does not favor any admissible text. We accepted 200,000 of 705,260 attempts.

**Does this single out the verse?** We repeated the pair experiment separately for all 298 verses of 60 letters, giving each its own transitions and 9,999 fresh rearrangements. Exodus 3:14 scored .0028 in this smaller run. Of the other 297 verses, 44 had equally small or smaller tails. Fully 116 of 297 passed the nominal .05 threshold. This is a poor way to distinguish an unusual message from ordinary biblical writing. Even that many pairs of consecutive letters do not capture how Hebrew words recur.

**What if the same word always looks the same?** Scramble each distinct word internally only once per draw and reuse its scrambled form at all occurrences. This keeps the repetitions and destroys much of the spelling. The mean rose to 8.84. We found 55,261 matches or better in 200,000 draws, raw tail **.27631**. Much of the apparent surprise depends on breaking the identity of a repeated word.

**Do the fragments of Israel require special placement?** Count distinct three-letter strings that occur both within words and across word boundaries. Of all 3,628,800 orders fixing the repeated positions, 1,600,560 have at least the observed two, giving **.44107**. We also asked how often any five-letter word has its last two overlapping triples echoed across boundaries. Only Nehemiah 2:2 among the other 297 length matches meets that description. Yet 1,497,600 of the restricted orders of this verse do so (41.27%). A single boundary can supply both. For example, אשר followed by אל produces both שרא and ראל. Rarity among other texts and ease of construction from this vocabulary are compatible.

[Sampling and exact enumeration](followup.py) · [Counts](followup.txt) · [Corpus driver](calibrate.py) · [Independent C++ sampler](calibrate.cpp) · [All 298 results](calibration.csv)

For the corpus check compile with `clang++ -O3 -std=c++17 calibrate.cpp -o ./calibrate`, then run `python3 calibrate.py ./calibrate`. The last column counts the original plus ties or better, out of 10,000. Random streams may differ across C++ standard libraries. The original three diagnostics are separate from the later corpus comparison. No result here identifies a second message beyond the wording itself.
