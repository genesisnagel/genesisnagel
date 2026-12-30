# Called by deeds

Arch Nagel · 29 December 2026

Moses asks for a Name in Exodus 3:13. One rabbinic answer to verse 14 is that the Names depend on what God is doing:

> כשאני דן את הבריות אני נקרא אלהים

"When I judge the creatures I am called Elohim." When making war on the wicked, God is called Tzevaot. When suspending a person's sins, El Shaddai. When showing mercy to the world, YHWH. "I am called according to My deeds" ([Exodus Rabbah 3:6](https://he.wikisource.org/wiki/שמות_רבה_ג)).

This is more than a proverb. Later mystics built on it. An introductory notice, placed at the front of the [Wikisource edition of Etz Chaim](https://he.wikisource.org/wiki/עץ_חיים/הודעה_ואזהרה) and later than the book itself, quotes the passage. In [Sha'arei Orah, Gate Six](https://he.wikisource.org/wiki/שערי_אורה_%28ג'יקאטיליה%29/השער_השישי), Joseph Gikatilla calls Elohim the Name "appointed over judgment." It is also a claim that the rest of the Bible can contradict. Does the wording of Scripture follow it?

## The test

I left out all of Exodus, which holds both the verse and the midrash's own prooftext. I then took every verse that has YHWH or Elohim, but not both, together with a word of judging or a word of mercy, but not both. Forms with possessive endings, such as "your God," were not counted, and the screen for “other gods” dropped any verse with a token ending in אחרים. Before counting I predicted that Elohim would accompany judging and YHWH would accompany mercy.

| | Judging | Mercy |
|---|---:|---:|
| Elohim | 29 | 17 |
| YHWH | 185 | 108 |

Pooled, there is nothing. Both Names go with judging 63% of the time. But books differ in which Name they prefer, so the planned test compares verses only within the same book, with Psalms divided into its five parts. There the odds ratio is 2.76 in the predicted direction, with an exact one-sided *p* of **.047**.

My first word patterns were careless. They also caught Midian, Elisha son of Shaphat, "our hands" and "her womb," and they read "my field" as Shaddai. An independent review found several of these after I had missed them. With all the false matches I know of removed, the counts are 25, 16, 167 and 104, the odds ratio is 3.05 and *p* = **.042**. Both runs are in the output. The corrections came after the first result, so the planned figure stands as the main one.

## Trying to break it

That is barely below .05, so I looked for reasons to doubt it. These checks use the corrected lists.

| Check | Result |
|---|---|
| Omit Psalms 73–89, the worst of the leave-one-out results | *p* = .137 |
| Require the Name within three words of the deed | *p* = .127 |
| Omit echoes of the prooftext and the refrain "for His mercy is forever" | *p* = .072 |
| Allow for clustering by chapter | 95% range for the odds ratio .87 to 10.67 |
| 2,000 random pairs of word lists of similar frequency | 60 do as well, *p* = .030 |
| All four Names with all four deeds | the midrash's matching ranks 22nd of 24 |

For each pairing of Name and deed we computed the log ratio of observed to expected co-occurrences, adding a half to each count before division. The expected counts use the frequencies within each stratum among verses containing any of the four Names. The last row ranks the sum of these log ratios across the whole scheme. Reassign the four deeds among the four Names in every possible way, and most of the other matchings fit the text better. The rank is only descriptive. It was 10th with my original lists, and it moves with a few rare words. Tzevaot is not especially tied to words of war (3 verses, 3.6 expected). Shaddai never meets my words for sin outside Exodus, though only 1.8 verses would be expected.

**I do not count this as a discovery.** There is a faint tendency in the predicted direction for two of the Names. It depends on a handful of psalms, and the full fourfold scheme does not hold as a rule of biblical vocabulary.

The Bible also shows the Name changing while the event stays the same. Of the closely matching verses I found with the two Names exchanged, eleven pair Samuel or Kings with Chronicles. In all eleven, Samuel or Kings has YHWH and Chronicles has Elohim. Psalms 14 and 53 differ in the same way. A deed cannot explain a difference between two tellings of one deed.

## The first four words

The verse begins ויאמר אלהים אל משה, "And Elohim said to Moses." I noticed what follows after the main test. The accompanying paper measures its concentration separately as an exploratory question.

I searched the Torah for "said" or "spoke," then YHWH or Elohim, then "to Moses," allowing up to two extra words on each side of the Name. The search finds 161 verses. YHWH is the speaker in 158. Elohim is the speaker in three:

| Verse | What is given |
|---|---|
| Exodus 3:14 | אהיה אשר אהיה |
| Exodus 3:15 | YHWH, "this is My name forever" |
| Exodus 6:2 | "I am YHWH" |

**Every time this formula has Elohim address Moses, the speech gives a Name.** After 6:2 the formula never uses Elohim again. The pattern is not confined to one verb. Exodus 3:14 and 3:15 use "said," and 6:2 uses "spoke."

Two limits matter. In Exodus 3:4 Elohim *calls* to Moses from the bush, outside this formula, and gives no Name in that verse. And the converse fails. In Exodus 6:29 YHWH is the speaker, and the speech still says "I am YHWH." One possible explanation is that distinct narrative strands introduce the Name at different moments. Our count cannot establish a composition history. It is still visible to any reader of the finished text.

I also tested two verbs of the verse against the rest of the Bible. Elohim stands beside "send" too rarely to compare (5 verses). YHWH stands beside "say" more often than Elohim does. The difference is concentrated in adjacent wording. When the verb is not next to the Name, the difference disappears (*p* = .44). The formula "thus says YHWH" is part of it but not all, since a weaker difference remains without it (*p* = .018, uncorrected).

## A reading

The midrash says a Name follows a deed. As a rule of vocabulary, that largely fails. But this verse suggests a different deed for Elohim. Here the general word for God is the one who speaks, and what it does is give way to a more personal Name.

The [Zohar (III 11a)](https://he.wikisource.org/wiki/זהר_חלק_ג_יא_א) reads the verse as three stages. The first אהיה is wholly hidden, אשר אהיה is ready to be revealed, and the last is like a mother who has conceived, still concealed, until verse 16, where Moses is told to bring the Name YHWH to the elders. The narrator's change of Name fits that movement. This is interpretation, prompted by the Zohar and not proved by the count.

## Limits

The word lists are mine and match unpointed spellings, so some false matches may remain. "Judging" includes human judges, and משפט can mean custom or rule. A verse can name God without God doing the deed in it. The midrash speaks of how God acts, and may never have meant a claim about word frequencies, so this result does not refute it as theology. The Zohar wording is my paraphrase.

*Reproduce:* `python3 arch.py [path/to/tanach.tsv]`, standard library only. Expected output is in `arch.txt`, including the original run and the corrected one. The [main study](README.md) includes independent checks and sensitivity to a single verse. I claim no priority for the observation about the three verses.
