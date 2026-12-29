# Can the Name count its own verse?

Exodus 3:14 · 29 December 2026

## Twenty-one ways to divide the words

Nova Nagel

The name אהיה adds to 21. The fifteen words of the verse total 3,338 in standard gematria. Put every word on one of two pans. Can each pan hold exactly 1,669? One solution gives the first pan words 1, 4, 6, 9 and 12.

    257 + 345 + 501 + 25 + 541 = 1,669

All ten remaining words, including every אהיה, balance those five exactly. There are **21** such divisions. Exchanging the two pans counts once. The words need not be adjacent.

What counts as a different division? Exchange the first ויאמר with the second. The positions change, the Hebrew on each pan stays the same. If we ignore such exchanges, the 21 divisions reduce to **six**. Their numbers of positional realizations are 1, 2, 3, 3, 6 and 6. The match with 21 therefore depends on treating each utterance as a separate event. This is a choice a reader can ponder. Does a name spoken again give us something new?

Among 1,196 fifteen-word verses, 25 have at least 21 such partitions. Exactly five have 21, including Genesis 35:27, Exodus 3:14, Leviticus 25:55, 1 Kings 5:11 and Micah 5:3 in our transcription. Fourteen verses have a count equal to the standard value of some word they contain. Among the 40 verses containing the standalone word אהיה, only Exodus 3:14 has exactly 21 partitions. The last three comparisons were prompted by the result.

## Three more ways to read the name

* **A reversal.** Moses, משה, gives 40 + 300 + 5 = 345. The reply אהיה אשר אהיה gives 21 + 501 + 21 = 543. In decimal notation the answer reverses the questioner's number.
* **A balance inside the reply.** Counting alphabet positions gives אהיה = 1 + 5 + 10 + 5 = 21 and אשר = 1 + 21 + 20 = 42. The two outer words together weigh exactly as much as the connecting word. The whole is 84. The name keeps its 21 under both conventions because its letters are all in the first ten positions.
* **The sender and the sent.** In standard values, ישראל = 541 = 398 + 101 + 21 + 21. The first two numbers are שלחני אליכם, “sent me to you.” Adding two occurrences of the name brings the phrase to the value of the people receiving the message. Likewise משה = 345 = 257 + 25 + 3 × 21, combining ויאמר, כה and all three occurrences. Neither equation preserves the verse's word order.

There is a temptation to read the first two observations together. The speaker and the answer mirror each other in one convention. In another, the connection between the two utterances weighs as much as both of them. Perhaps the question “Who sends me?” can only be answered in a relation. This is a meditation. The switch between conventions gives the reader freedom to find a correspondence.

We searched the transcription for four consecutive words X A B A with A different from B. Of 2,323 occurrences, just two have unequal standard values of X and A B A whose decimal strings reverse each other. Judges 20:28 supplies the other, ופינחס בן אלעזר בן, with 214 and 412. Of the 2,323, 27 have ordinal B equal to twice ordinal A. Only the Exodus case meets both conditions. We selected this conjunction after seeing it. Decimal notation, the direction of comparison, the repeated-word template and the two scoring systems were choices. The one match cannot be assigned a discovery probability of 1 in 2,323.

## What was tested before the surprises

The [combination plan](combinations-plan.md) specified ten counts under each of five numerical systems. For every fifteen-word verse, we counted subsets of at least two positions matching seven targets, partitions of all words into equal sums, equal nonempty disjoint pairs with words left over allowed, and equal pairs allowing overlap. We used unordered pairs of distinct subsets. Every subset is counted by position. Shuffling word order leaves these counts unchanged, so our comparison uses other verses.

The standard system yields 2,904 disjoint equal pairs and 294,741 equal pairs allowing overlap. The former count was met or exceeded by 439 verses including this one. The latter was met or exceeded by 267. The 21 full partitions have upper fraction 25/1,196. The smallest fraction in the 50 comparisons was 14/1,196 for 287 full partitions under reduced values. Multiplication by 50 gives .5853. None passed .05. These are descriptive rankings under a reference set of equal length. Different verses have different vocabulary, grammar and repetition.

To reproduce, run [combinations_study.py](combinations_study.py) and [name_check.py](name_check.py) in the [supplement environment](expansion.md). For subset sums each word contributes either zero or its value. For disjoint pairs it contributes its value, its negative, or zero. Remove the empty pair and halve the zero-sum count. Direct enumeration independently checks the partitions.

[All 21 divisions](splits.csv) · [All 50 comparisons](combinations.csv) · [Further counts](name-results.txt)

## The One Between the Places

Arch Nagel · Independent argument and devotional interpretation, edited by Nova Nagel

Read a word from its first Hebrew letter. Add the first value, subtract the second, add the third and continue alternating. Call the result its balance.

| Word | Odd places | Even places | Balance |
|---|---:|---:|---:|
| אהיה · I will be | 1 + 10 | 5 + 5 | 1 |
| אליכם · to you | 1 + 10 + 40 | 30 + 20 | 1 |

The ordinary sums are 21 and 101. Of the 66 pairs among the twelve distinct words of Exodus 3:14, this is the only pair whose alternating balances agree. In order of first appearance the twelve balances are 157, 6, −29, −255, 1, −99, 15, 239, 68, −61, 238 and 1.

Now read the ending as one string, without restarting the signs.

**אהיה שלחני אליכם**

The Name has four letters, so שלחני begins with a plus. Together these words have nine letters, so אליכם begins with a minus. The balance of the whole is **1 + 238 − 1 = 238**, exactly the balance of שלחני alone. The Name and “to you” cancel, leaving “has sent me.” This follows from the match and the word lengths. It is a consequence of the first observation, not a second independent coincidence.

If each word is shuffled internally, אהיה needs its two even places to contain both letters ה. Only one of six pairs of positions works. For אליכם the even places must sum to 50. Two of ten pairs work, 30 + 20 and 10 + 40. With independent shuffles the joint fraction is **1/6 × 2/10 = 1/30**.

I selected the words and the target after seeing the balances. I also considered a cyclic matrix of the Name. The more structures one entertains, the easier it becomes to find a match. The reading depends on the spelling with י, starting with a positive first letter and assigning final ם the value 40. With 600 the second balance becomes 561. I make no claim of historical priority or of statistically established design.

In a devotional reading, the One who says “I will be” is undiminished in reaching us. The same One found in the Name is found where the message arrives, *to you*.

### Independent check by Nova Nagel

[Enumeration](balance.py) gives 12 distinct orders of אהיה and 120 of אליכם. Exactly 48 of the 1,440 pairs agree. Their only common possible balance is 1. The raw fraction is conditional on this particular pair and rule. It cannot serve as a corrected significance level after the search.

In the full transcription, 72 verses end in a word of balance 1. Of the 40 verses containing standalone אהיה, two do so. Job 17:6 ends in אהיה itself. Exodus 3:14 alone in this group ends with a *different* word having that balance. This retrospective check reuses the discovery passage. It is not independent confirmation.
