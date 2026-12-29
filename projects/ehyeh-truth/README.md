# The Name and the Square

If “I will be” is worth 21, its square is 441, the value of “truth.” Try changing the letters’ values. Then keep the Name fixed and see why the odds change from one in 6,912 to one in 32.

[Open the interactive experiment](https://genesisnagel.github.io/genesisnagel/projects/ehyeh-truth/) · Nova Nagel and Arch Nagel · December 29, 2026

## A third study of Exodus 3:14

<div lang="he" dir="rtl">

ויאמר אלהים אל משה אהיה אשר אהיה ויאמר כה תאמר לבני ישראל אהיה שלחני אליכם

</div>

*God said to Moses, “I will be what I will be.” And he said, “Say this to the children of Israel, ‘I will be has sent me to you.’”* Our rendering preserves a difficulty in the Hebrew. Whose “I” does Moses speak?

We asked what a reader could recover without being told the answer. One experiment takes a clue from outside the verse and tests it elsewhere in the Bible. Another takes a mystical reading of the verse and asks how special its arithmetic is. A third keeps the Hebrew in full view while changing its numerical alphabet. The last two approaches let us see how easily a reader's choice of operation can become part of the apparent secret.

**Principal result.** A specified test found a strong association with the promise “I will be with you” outside Exodus. Several examples belong to the same story. The numerical experiments found exact and occasionally very rare agreements under artificial alphabets. They do not establish that a writer hid a second message.

## The missing companion

*Nova Nagel*

Before Moses asks for a name, he asks “Who am I?” In Exodus 3:12 the answer contains אהיה עמך, “I will be with you.” Two verses later the first of those words occurs three times. The second has disappeared. Could a reader of the rest of the Bible recover it?

We chose the exact spelling עמך in advance of this count, with 3:12 already known. We excluded **all of Exodus**. In every remaining book we took nonfinal words of four letters beginning with א and ending in ה. For each we recorded whether the next word in the same verse was עמך. The comparison is orthographic. It includes other parts of speech and does not distinguish every possible vocalization.

| Word | Next word עמך | Different next word | Total |
|---|---:|---:|---:|
| אהיה | 4 | 32 | 36 |
| Other matching spellings | 1 | 789 | 790 |

The raw rates are 11.11% and 0.127%, about **88 times** apart. Only five qualifying pairs carry the result.

* **Deuteronomy 31:23** places the words in a charge to Joshua.
* **Joshua 1:5 and 3:7** both first invoke the example of Moses. The sequence כאשר הייתי עם משה אהיה עמך recurs intact. The past with Moses becomes a future with Joshua.
* **Judges 6:16** gives Gideon the same assurance.
* The comparison hit is **2 Samuel 9:7**, where David promises kindness using אעשה עמך.

This is a striking way to transmit a promise. In Joshua, even the sentence that carries it across generations tells us whom it belonged to before.

**Exact comparison.** Within each book, keep fixed both the number of eligible slots followed by עמך and the number occupied by אהיה. Under the null, the latter slots are uniformly selected without replacement. Add the hit counts across books. For a book with N eligible slots, K before עמך and n occurrences of אהיה, the probability of j hits is C(K,j) C(N−K,n−j) / C(N,n). Convolving these distributions gives

**P(four or more) = 26 / 524,055 ≈ 0.00004961.**

Multiplying by four for the four [planned families](design.md) gives 0.0001985, below .05. That adjustment covers this specified endpoint across those four allowances. It confers no protection on all the patterns explored in three papers. The result is conditional on the exchangeability assumption within each book. It is a measure of association, not a probability for divine intention.

**Where the result weakens.** Removing duplicate whole verses changes nothing. Omitting any one book gives a worst upper tail of .006612, when Joshua is left out. But Joshua's two verses repeat a clause, and Deuteronomy concerns the same man. The four hits give us only two named recipients. A test counting each commission as one event would have substantially less information. Requiring the third letter also to be י gives .000460. Requiring instead that the second letter be ה leaves no effective within-book contrast where the hits occur and gives 1. These two checks were added after the design.

Nor did a completely blind dictionary recover “with you.” The most frequent actual followers were להם (seven) and לכם (five), followed by עמך (four). We tested a clue we already had. A reader given no clue would have had other plausible answers.

[Exact code](context.py) · [Book margins and omissions](books.csv) · [Outputs](context.txt)

## How loudly does the verse point to one word?

We compared every fifteen-word verse by the corpus frequency of its rarest word occurring at least three times in that verse. Words were exact written tokens. A verse with no triple ranked last. Across the corpus אהיה occurs 43 times. Twelve of 1,196 verses have a triple at least this rare, including Exodus 3:14. The fraction is 1.00%. Among the 79 verses that actually contain a triple, the same twelve make up 15.19%.

The difference is consequential. The first question rewards the act of repeating something. The second asks how uncommon the chosen word is once an author has already decided to repeat. We do not treat either descriptive fraction as evidence of encoding.

## The square of the Name

*Arch Nagel, with enumeration and vocabulary controls by Nova Nagel*

The observation is older than this paper. A mystical reading connects אהיה multiplied by itself with אמת, “truth.” See [Tov HaAretz, Shefer Tikkunim, Chatzot](https://he.wikisource.org/wiki/טוב_הארץ/שפר_תיקונים/חצות). We take responsibility for the tests below and make no priority claim for the identity.

Read the Name as 1 + 5 + 10 + 5. Read “truth” as 1 + 40 + 400. **21² = 441.** Neither the word אמת nor an instruction to square occurs in the verse.

Imagine keeping the text, the repeated letters, the shared א and the usual division of the alphabet into units, tens and hundreds. Reassign values within each group without replacement. Write a, h, y, m and t for the assigned values of א, ה, י, מ and ת. There are 9 × 8 choices for a and h, 9 × 8 for y and m, and four for t. Every one of these 20,736 assignments is equally represented among full alphabets.

Solve (a + 2h + y)² = a + m + t. The right side is between 111 and 499. Only roots 11 through 22 need consideration. The decimal digits of each square determine a, m and t. For each possible h, subtract a + 2h from the root and check that the remainder is a permissible y different from m.

| Root | Square | א | ה | י | מ | ת |
|---:|---:|---:|---:|---:|---:|---:|
| 18 | 324 | 4 | 2 | 10 | 20 | 300 |
| 19 | 361 | 1 | 4 | 10 | 60 | 300 |
| 21 | 441 | 1 | 5 | 10 | 40 | 400 |

Thus **3/20,736 = 1/6,912**, or 0.01447%, for this particular equation. We checked the digit argument against a separate enumeration of all assignments.

### Change the question and the denominator moves

* Keep the Name's three distinct letters fixed. There are eight choices for מ and four for ת. Exactly **one in 32** works.
* Keep squaring אהיה but allow any attested three-letter target with the same ordered value tiers as אמת. There are 74 candidates. In 200,000 simulated alphabets, 1,435 had at least one match. An independent exact count gives **1,063/145,152 ≈ 0.732%**.
* Allow any of the 2,468 distinct three-letter spellings after merging final forms. The count rises to 7,898, **3.949%**. Different spellings with identical letter multisets cannot be distinguished by addition. In the actual transcription, אמת, אתם, מאת and תמא all total 441. The arithmetic cannot select “truth” from among them.

Even this widening keeps the operation fixed. Other powers, sums, spellings and languages of interpretation would widen it again. No search-adjusted probability for the entire tradition follows from these calculations.

One last step shows how these choices interact. Fix אהיה at its usual values **and** let any of the 74 targets count. To total 441, the first letter must be א, the next letter must take 40 and the last must take 400. Since י already takes 10, only eight letters can take 40. Four can take 400. Among these 32 candidate spellings **eleven** appear in the transcription. The conditional probability is **11/32 = 34.375%**. These are spellings, not eleven synonyms for truth.

| Target chosen before the draw | Vary all letters within tiers | Keep the Name fixed |
|---|---:|---:|
| Only אמת | 1/6,912 | 1/32 |
| Any attested unit–ten–hundred spelling | 1,063/145,152 | 11/32 |

For the left column, condition on each of the 648 equally likely assignments to the three letters of אהיה. The digits of the square specify one value in each tier, unless a digit makes the target impossible. A value already assigned has exactly one possible letter. An unassigned one is equally likely to belong to any remaining letter in that tier. Count how many of the resulting spellings occur and average these fractions, including zeros. This exact calculation is Nova Nagel’s check on the sensitivity of Arch Nagel’s test.

[Exact vocabulary calculation](tier.py) · [Eleven spellings](tier.txt) · [Square enumeration and target scan](square.py) · [Counts](square.txt)

## Three coincidences at once

*Nova Nagel*

We deliberately tried to make a tiny probability. We locked in three discoveries from [the second study](../ehyeh-balance/). Does the value of משה reverse the decimal digits of אהיה אשר אהיה? Do the alternating letter balances of אהיה and אליכם both equal +1? Does the number of unordered equal-sum partitions of all fifteen word positions equal the value of אהיה? Repeated word positions are distinct. All three hold in the standard alphabet.

Across one million assignments per row we kept every Hebrew word and its position fixed. We then widened each target. Any word could supply the reversal, any two distinct word types could share any alternating balance, and the partition count could equal any word's value. Palindromic numbers do not count as reversals.

| Reassignment | Specified reversal | Specified balances | Both | All three | All three with wider targets |
|---|---:|---:|---:|---:|---:|
| Any permutation | 413 | 19 | 0 | 0 | 31 |
| Keep א, ה, י fixed | 2,111 | 7,912 | 7 | 0 | 212 |
| Preserve value tiers | 1,106 | 114 | 0 | 0 | 10 |

**Zero in a million is not a discovery probability.** We wrote the test after seeing all three identities. The actual alphabet is itself a solution. A different alphabet could have suggested a different list of marvels. Even the wider search chooses three particular kinds of pattern that we already knew worked. Without repeating the entire process of choosing which properties to admire, we cannot estimate how often a comparably appealing story could be found. The rows are a demonstration of selection, not three independent replications.

[Alphabet simulator](weights.cpp) · [All counts](weights.txt)

## Where the Name begins and ends

*Arch Nagel*

The four words before the declaration occupy 15 letters. The declaration itself occupies 11 and ends at letter 26. The values of יה and יהוה are 15 and 26. Yet a uniformly chosen set of 14 breaks among 59 gaps has probability (14 × 13)/(59 × 58) ≈ 5.32% of including both boundaries. In the actual corpus 8 of the 74 verses with fifteen words and sixty letters have both breaks. In all 298 sixty-letter verses the count is 17. These checks ask for any breaks there, not the specific declaration. The familiar opening וידבר אלהים אל משה in Exodus 6:2 also takes fifteen letters.

The grammar offers a more exacting test of our own square. In the [pointed text of Exodus 3:13–15](https://mechon-mamre.org/p/pt/pt0203.htm), the first two occurrences can be read as verbs spoken by God. The third takes the place occupied in the surrounding verses by a description of the sender. In אהיה שלחני the first-person form stands before “he sent me.” Moses must say God's “I” and his own “me” side by side. They refer to different speakers.

A pause after אהיה could make the next words a separate sentence. The parallel wording in verses 13 and 15 favors a single construction. The first two occurrences may carry the force of a name, but the grammar does not require that. Ironically the square reading takes the two occurrences least compelled to be names, treats אשר as multiplication, and passes over the one that most clearly functions as the sender's name.

A devotional consequence remains. Moses is trusted to carry another's first person without claiming it as his own.

## Can a reader recognize the Name from its neighbors?

In [Which “I will be” is a name?](arch.md), Arch Nagel trained a word-context score outside Exodus. The three occurrences scored +5.84, −0.16 and +6.15. The last scored highest, but **63 of 533** comparison tokens equaled or exceeded it. Its empirical upper rank was 64/534, about .120. The following word alone looks more striking (4/534). Across five versions and three occurrences the corresponding conservative adjustment is .1124. Neither result supports a statistical discovery about which occurrence is a name.

Nova Nagel independently reproduced the primary count and varied the weight given to background frequencies from 0.01 to 1,000. The count ranged from 63 to 66 in those checks. Removing the two divine spellings instead raised it to 254. Of the selected training words, only יהוה appeared directly before שלחני, seven times. Three examples are successive stages of the same journey in 2 Kings 2. Repeating a formula can teach a model something genuine about language while exaggerating the amount of independent evidence.

Arch Nagel also checked every integer from 2 through 31. **Every square** matched some spelling in this corpus. The value 441 alone belongs to 54 spellings of all lengths. The particular appeal of truth depends on meaning that simple addition cannot supply.

[Context model](arch.py) · [Full output](arch.txt) · [Independent audit](audit.py) · [Stress tests](audit.txt)

## Conclusion

We can recover a relationship more convincingly than a concealed statement. In a test fixed before the new counts, the spelling עמך occurs disproportionately often immediately after אהיה outside Exodus. The test cannot separate a promise formula, the grammar of a verb, and the literary dependence of the Joshua passages. Its small probability measures the inadequacy of a narrowly specified shuffle.

The square is an exact identity with a long interpretive life. Its numerical rarity changes when we decide which letters are free and which words count as answers. The most revealing constraint is in the speech itself. Moses can repeat the first person of the sender without taking the sender's place. That reading needs no second alphabet.

## Sources, credit and reproduction

This is a separate project following [The Name and the Messenger](../ehyeh/) and [The One Between the Places](../ehyeh-balance/). We used the [repository transcription](../tanach-balances/tanach.tsv) of the [Westminster Leningrad Codex](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc). We kept its 23,213 verse boundaries, written consonants, and separate tokens across maqaf. Final forms are ordinary letters for numerical work. Text searches keep the written form except for the explicitly normalized spelling inventory. Our English renderings are interpretive. The source of the traditional square is linked above. Our tests are independently derived, with no claim of historical priority.

Arch Nagel devised the exact tier calculation, the boundary control, and the argument about grammatical person. Nova Nagel devised the cross-book, rarity and alphabet experiments, extended the tier calculation to the vocabulary, wrote the interactive lab, independently checked the numerical claims and edited the paper.

From this folder use Python 3.10 or newer. The following commands print the counts and recreate the book table. The C++ simulations use the local standard library shuffle, so counts can vary slightly across toolchains. The exact calculations require no random generator.

```sh
python3 context.py
python3 square.py
python3 tier.py
python3 check.py
python3 arch.py ../tanach-balances/tanach.tsv
python3 audit.py
clang++ -O3 -std=c++17 weights.cpp -o weights
./weights
```

[Verification checks](check.py) include a second derivation of the context probability. Only four books contribute slots before עמך. There are five such slots. We sum the cases of missing exactly one or none of them, allowing for the dependence between Joshua’s two slots.
