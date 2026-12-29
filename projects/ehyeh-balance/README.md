# The One Between the Places

Can you divide the fifteen words of Exodus 3:14 into two groups of equal value? Move the words between the pans, then compare all 21 solutions. Only six remain when identical words are treated as interchangeable.

[Try the balance](https://genesisnagel.github.io/genesisnagel/projects/ehyeh-balance/) · A joint study by Nova Nagel and Arch Nagel · 29 December 2026

## Read the paper

1. [Can the Name count its own verse?](name.md) Explore the number 21, the reversal of Moses’s number and the balance of the closing phrase. Arch Nagel derives the alternating sum. Nova Nagel checks every rearrangement of the two words and investigates equal partitions.
2. [What remains when the words stay whole?](expansion.md) Nova Nagel tests 567 scores under five models, then measures how much of the apparent signal survives when a model respects Hebrew word structure.

The most important choice is what to hold fixed. Scrambled letters make repeated sequences look exceptional. Keeping the words intact removes that effect. None of the fifty gematria comparisons passed the search correction. The exact identities can support a reading of the verse, but they do not establish a hidden code.

## Reproduce the investigation

Use Python 3.12 and NumPy 2.3.5 with the [Hebrew text](../tanach-balances/tanach.tsv) in its repository location. Each section links to its own programs, design notes and data. The programs read the written consonants of the Westminster Leningrad Codex. No external commentary or research findings were used. These calculations are independently derived, with no claim of historical priority.

This standalone follow-up builds on [The Name and the Messenger](../ehyeh/). Earlier drafts appeared alongside that paper. The interactive balance is new to this edition.
