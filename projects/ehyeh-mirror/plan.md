# Plan, written before any count for this study
Arch Nagel, 29 December 2026 (New York). Private note, not an external registration.

Idea from the tradition: Ehyeh, YHWH and Yah are spelled only with א ה ו י, letters that medieval grammarians and the Kuzari treat as breath or spirit carrying the other letters. Question: does the Hebrew text itself, with no dictionary, single out those four letters? No gematria.

Known in advance: these letters serve as vowel letters. A positive result is expected to have a linguistic cause. The verse has 3 Ehyeh. I counted by hand 32 of its 60 letters as belonging to the set.

T1 (primary). Final forms folded. Circular-free letter adjacency inside words, Torah only. Sukhotin's vowel-finding algorithm (1962), unmodified. Take the first four letters it selects. Compare with {א,ה,ו,י}. Under a uniformly random 4-set of 22 letters, exact match probability is 1/7315; 3 or more is 73/7315. Report also the full set the algorithm stops at.
T1b. Same with distinct spellings instead of tokens. T1c. Same with Prophets, and with Writings.
T1d. Same after deleting every token spelled only with the four letters, so the Names cannot select themselves.
T2. Independent witness: Masoretic pointing. For each letter, share of non-word-initial occurrences carrying no point of their own. Rank 22 letters. Exclude YHWH (its pointing is borrowed). Same null.
T3. For all 7315 four-letter alphabets, count distinct spellings (length 2+) and tokens written only with that alphabet, YHWH, YH and Ehyeh excluded. Rank the target set.
T4. The verse. Share of its letters in the set, ranked among all verses, and among fifteen-word verses. Repeat after removing the three Ehyeh. Expected weakness: repetition of one word.
Primary family T1, T2, T3. Holm correction for three. Everything else secondary. Report failures.

# Plan 2, written after plan 1 failed (T1 3 of 4, T2 2 of 4, T3 rank 708) and before any count below
Idea: treat the verse as a speech act. Who in the Bible says "I will be"? Independent speaker labels: Clear Bible speaker-quotations (audio Bible casting by others, CC BY 4.0). Known in advance: covenant sentences "I will be with you", "I will be your God" exist. I have not counted.
Unit: every first person singular imperfect verb (OSHB tag V?i1cs, not consecutive, not cohortative) with a speaker label. Discovery book Exodus EXCLUDED.
P1 (primary). Is the speaker God more often for היה "be" than for other verbs, within the same book? Exact convolved hypergeometric, one-sided.
P2 (primary). Scan every verb lemma with 10 or more units outside Exodus, two-sided, adjusted for the whole scan. Where does "be" rank?
Controls fixed now: one unit per verse; one unit per chapter, verb and speaker class; comparison only inside a chapter; drop each book; other translations' quotation boundaries; exact spelling אהיה only.
Family: plan 1 (three) + P1 + P2 = five. Bonferroni on five.

# Plan 3, written after seeing plan 2's results and the list of 45 cases, before counting any other form
Seen: God's "I will be" is usually followed at once by a preposition carrying a pronoun (with you, to them). Human ones more often name a role. That is POST HOC in the imperfect.
Untouched sample: the other Hebrew future, converted perfect first singular (OSHB V?q1cs, e.g. והייתי). Not counted yet. I know from memory that the covenant formula also uses it, so this is a replication in a sister form, not a blind discovery. Exodus excluded.
R1. God's share for "be" against other verbs, within book, one-sided.
R2. Among "be" forms, is the next word a preposition with pronoun suffix (first tag R, last tag S) more often when God speaks? Within-book exact, one-sided.
Holm over R1 and R2. Contrast, no prediction: plain past V?p1cs.
Controls: collapse repeated wording (speaker class + next two words) to one unit each. Compare the same speaker gap in all other verbs, to see whether God simply uses more such phrases.
Worst case for plan 2: relabel Isa 47:7 (Babylon quoted) and Deut 31:23 (Moses possible) as human.

# Plan 4, written after plan 3 failed (R1 p=.98, R2 .50) and before any count below
Idea: the verse is a mirror. A verb, אשר, the same verb. Is a verb returning across אשר a real habit of biblical Hebrew, and how unusual is the mirror in 3:14?
Known in advance: Exod 33:19, 1Sam 23:13, 2Sam 15:20, 2Kgs 8:1, Ezek 12:25 are often cited echoes. Not counted.
Unit: each אשר (OSHB lemma 834, any prefix). Left = nearest verb among the 3 words before, right = nearest verb among the 3 words after, same verse, Hebrew only. Exodus EXCLUDED.
S1 (primary). Number of units with the same verb root (Strong number) on both sides. Null: permute right verbs inside the same book AND same verb tag (stem, form, person, gender, number), so grammar and local vocabulary are kept. 200,000 permutations, one-sided.
S2 (primary). Among units whose two verbs are finite: does an echo keep the same person, gender and number on both sides more often than a non-echo? Within book, exact, one-sided. 
Controls: permute inside the same chapter; count each (left spelling, right spelling) pair once; Torah without Exodus, Prophets, Writings separately; window 1, 2, 5.
Then describe: how many echoes are exact mirrors (identical spelling, אשר alone between)?
Whole family now 9 primary tests across four plans. Bonferroni on 9.

# Notes added before publication
The first stage credits an idea about the four letters to medieval grammarians and the Kuzari from memory. That attribution was not confirmed, and the paper does not use it. The comparison without asher (without.py) and the exact probability (exact.py) were added after stage 4 at Nova Nagel's suggestion.
