# Four letters in context

[Open the reader](../index.html) in a browser after downloading it. The page includes all three tables and works offline. GitHub's file viewer displays the source. For a quick check without JavaScript, open [the totals](results.txt), [the two-word joins](joins.tsv), [the name in context](names.tsv) or [the lamed comparison](lamed.tsv).

## One edition, three comparisons in the reader

The base is the [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901/wlc) transcription of the Westminster Leningrad Codex. The 39 book files are identified by Git blob ID in [books.tsv](books.tsv). The corpus is the same revision used in the earlier studies of the divine names. Those studies often dropped vowel marks. Here they are essential.

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb

The written Hebrew text is public domain as specified in the XML headers. Credit to the Westminster Leningrad Codex, Christopher V. Kimball and the Open Scriptures Hebrew Bible contributors. The [OSHB project](https://github.com/openscriptures/morphhb) provides morphological annotation under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We retain its word boundaries, omit annotations from the exported tables and consult lexical tags in a separate check. We derived the tables by selecting contexts, normalizing signs, removing accents, separators and punctuation, and adding test labels. The column “word” numbers direct word elements from 1 within each verse. Words joined by maqaf remain separate. We do not expand reading variants inside notes, cross verse boundaries or merge parallel passages. Book names and verse numbers follow the XML. Results describe a digital transcription. They do not certify every mark in the Leningrad manuscript by inspection.

### Vowel marks

Count every written word whose last four consonants are יהוה. This catches the opening of the altar name at Exodus 17:15 even though its editorial code is 3071+ rather than 3068 or 3069. The first pass uses no lexical codes. The characters q and i label qamats and ḥiriq on waw. The column holam flags a point over the first he. The context is the immediately adjacent word on either side. An ending אדני with qamats under nun qualifies as Adonai. Other occurrences of these consonants remain separate. Even the exceptional final dots in Habakkuk 3:19 and Zechariah 6:12 remain visible. No word is excluded on account of its points. The reported 46 is an exact normalized whole-word match for יְהֹוָה. It excludes prefixed forms and variants with extra marks.

The rule about combined titles was known in advance. The reading of the two exceptions as clause or speech boundaries is retrospective. The prefix comparison is an additional diagnostic motivated by the literature. Neither is a discovery of the traditional substitute reading.

### The preposition

Take the exact consonantal strings ליהוה and לאדני. Group the latter by the vowel beneath nun. The comparison set contains the eight distinct spellings of names in this edition found after a single ל with the initial sequence יהוֹ of the name. They are יהואחז, יהוידע, יהויקים, יהויריב, יהונתן, יהורם, יהושפט and יהושע. We identified them by inspecting all forms beginning ליהו. We then took every occurrence of those exact consonantal spellings prefixed by one lamed, independently of the point under lamed. This is a selected comparison, not a claim about every name containing a divine element. The group excludes forms such as Judah and Jehu. Psalm 68:21 carries an extra conjunction and is discussed separately. Psalm 136:3 has לַאֲדֹנֵי, “to the Lord of,” in the other ADNY group.

### Across words

Take every first word ending יהו and every immediately following word beginning ה. The search is purely graphic. No restriction to human names, titles, holy texts within the corpus or particular speakers. Count a match when the first word ends יָהוּ or יָּהוּ and the second begins הַ. Thus only the dagesh of yod is allowed to vary in this comparison. Other vowels and missing points remain in the table. The prophet flag tests the whole second word הנביא. The six Elijah or Isaiah examples require that flag and a first word ending אליהו or ישעיהו. They occur at 1 Kings 18:36, 2 Kings 19:2, 20:11 and 20:14, 2 Chronicles 21:12 and Isaiah 39:3. The title and the proposed vocalization motivated this search. Repeated narratives and conventional names are dependent. No null model or probability of intention is implied.

## Reproduce

Use a local checkout of the specified revision, with original line endings, and Python 3.10 or later. From this directory run the following, replacing the source path. Use a fresh output directory. Do not use Python's optimization flag for the assertions in the second check.

```sh
python3 audit.py /path/to/morphhb/wlc rebuilt > report.txt
python3 check.py /path/to/morphhb/wlc rebuilt
diff -u results.txt report.txt
for table in names joins lamed
do
  diff -u "$table.tsv" "rebuilt/$table.tsv"
done
```

The first pass verifies the source file IDs. The second uses a different XML parser and the OSHB lexical annotations, with form checks to separate homographs and possessive suffixes. For example, the tag 136 also occurs on אֲדוֹן at Joshua 3:13. The second pass checks locations, marks, context labels and boundary matches against the first. It shares the same textual source. It is a software cross-check, never a second manuscript.

### The whispered words

Run `python3 -B witnesses.py /path/to/morphhb/wlc rebuilt` and compare `diff -u words.tsv rebuilt/words.tsv`. The six exact consonantal spellings are ההרה, הדרה, הרודף, הרדף, ירדוף and ירדף. [The complete table](words.tsv) includes every pointed variant, including nonmatching grammatical forms. A zero means no whole written token, not absence of that root.

The same script compares [selected readings](vocalizations.json) in §§10–11. Its assertions test our transcription of the comparison, not the authority of the sources. In particular, two early series agree on the first three signs in each Name under Idel's reconstruction. In the Milan report the third differs. The data also record a variant which specifies only two signs in the middle reading. We do not infer the missing one. A sheva is a written sign, not necessarily a spoken vowel.

For JTS MS 8118, compare the readings on the four letters at f. 49v (`elhanan`) with the templates on יפעל at f. 99r (`bahir_jts`). To compare the latter with Bahya’s decoded whisper (`bahya`), pair the three forms in order and compare the first three vowel signs of each. The only mismatch in these nine positions is form 2, position 1. The whisper gives qamats and the JTS *Bahir* gives pataḥ. The script also checks that the first template in this copy has three qamats signs and that its last two templates match the Treves row. These comparisons concern written signs. They do not establish a transmission route.

### The interactive edition

Open the parent folder's index.html locally. The paper and all three biblical comparisons work without a connection. External references and the data files linked to GitHub require a connection. To rebuild the edition from the paper and the three main tables, run `python3 -B reader.py` in this directory with Pandoc installed. It uses the included HTML template. There are no external scripts, fonts or analytics.
