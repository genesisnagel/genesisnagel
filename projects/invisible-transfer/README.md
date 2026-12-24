# The Invisible Transfer

Can you tell who won an instant runoff if you know every rank count and every head-to-head result? Try eight voters, then ten, then eleven. The largest number of possible winners goes from two to one to three. What matters is which preferences travel together on each ballot.

[Try the experiment](https://genesisnagel.github.io/genesisnagel/projects/invisible-transfer/) · [Construction](model.js) · [Independent check](verify.py)

## Eight voters, one invisible change

Read ABCD as A first and D last. Start both elections with two copies each of ABCD, BACD and CABD. Add the last two ballots below.

| Extra ballots | First round A/B/C/D | After D leaves A/B/C | Final |
|---|---|---|---|
| CBAD and DABC | 2/2/3/1 | 3/2/3 | A beats C 5–3 |
| CABD and DBAC | 2/2/3/1 | 2/3/3 | B beats C 5–3 |

A and B switch places in the middle of both extra ballots, once in each direction. The changes cancel in the rank counts and in the A versus B tally. No other comparison changes. But only the ballot starting with D moves in the first transfer. The ballot that balances the published numbers stays with C.

So a reader can verify every entry in both tables and still need more information to reconstruct the count. These are different fictional elections. This observation supplies no evidence of misconduct.

## Exact result

Fix four named candidates and n positive whole ballots, each ranking all four strictly. A candidate with more than half the current votes wins immediately. Otherwise eliminate the unique lowest candidate and transfer each ballot to its highest remaining choice. Exclude profiles needing a tie break, including a tied final. Equal counts elsewhere are allowed.

Group the eligible profiles by their identical 16 candidate-by-position counts and six labeled pairwise preference counts. Let M(n) be the largest number of distinct winners in any one group. It is a worst case, and says nothing about how often ambiguity occurs.

| Voters | M(n) |
|---|---|
| 1–7, 10 | 1 |
| 8, 9, 12, 13, 16 | 2 |
| 11, 14, 15 and every n ≥ 17 | 3 |

### Why the upper bounds hold

The first tallies are fixed. An immediate winner is fixed too. Otherwise the same D leaves first, so at most three candidates can win. Write d for D's votes and a ≤ b ≤ c for the other first tallies. Each exceeds d. Once a second candidate leaves, the fixed head-to-head tally determines the final.

If d = 0 the next tallies are fixed. If d ≥ 1 then n ≥ 4d + 3. At seven voters the only positive case is 2,2,2 plus one D vote, leaving a tie for last. At ten the possibilities with d = 1 are 2,2,5 or 2,3,4 or 3,3,3. In the first case the candidate holding five cannot lose a strict final or be eliminated. In the second, only the candidate starting at two can be uniquely last, and nobody can exceed five after one transfer. The third leaves a tie for last. A unanimous profile always supplies one winner.

For three winners the pairwise contests among the survivors must form a strict cycle. Indeed a majority after D beats both rivals head to head. A candidate who beats both can only win or be eliminated, in which case there is just one possible winner of the other pair. Without such a candidate, all three need a strict pairwise win, requiring a cycle. Consequently nobody can win immediately after D and each survivor must be able to leave second. To eliminate the candidate starting at c, both others need at least c + 1 votes. Thus

    d ≥ (c + 1 − a) + (c + 1 − b) ≥ 2.

This forces n ≥ 11 and n ≥ 3c + 2. At 12 or 13, d must be 2 and c at least 4, impossible. At 16, d ≤ 3 so c ≥ 5, also impossible.

### How to attain the bounds

For two winners use the eight-voter switch above. Set q = floor((n − 2)/3) and k = n − 2q − 1. Use q copies each of ABCD and BACD and k − 1 copies of CABD before adding the two extra ballots. For 8, 9, 12, 13 and 16, q ≥ 2 and q < k < 2q + 1. D leaves, then the unboosted one of A and B leaves. The other beats C by 2q + 1 votes to k.

For three winners start with two copies each of ABCD, BCAD and CABD, plus one more ABCD. Add one row of four ballots.

| Winner | Four additions | After D leaves A/B/C | Final |
|---|---|---|---|
| A | BCAD CABD DACB DBAC | 4/4/3 | A over B |
| B | BACD CABD DBAC DCAB | 3/4/4 | B over C |
| C | BACD CBAD DABC DCAB | 4/3/4 | C over A |

From row A to B, exchange A and C in positions two and three of BCAD and DACB in opposite directions. From B to C do the same with A and B on CABD and DBAC. Thus both tables stay fixed. The three winning pairwise margins are 3, 3 and 1 respectively.

To extend this family put e = (n − 11) mod 3 and t = (n − 11 − e)/3. The listed three-winner sizes are exactly those with t ≥ e ≥ 0. Add t copies of the triple ABCD, BCAD, CABD to every profile. Each triple adds one first vote per survivor and increases all three cycle margins by one.

Now add e copies of DBAC to each profile. In the C-winning profile alone, replace each new DBAC together with one CABD by DABC and CBAD. This is the original invisible switch. Enough CABD ballots exist because t ≥ e. D still comes last with 2 + e against 3 + t. The extra transfers always help a candidate who was already above the lowest, so the second elimination stays unchanged. Each extra ballot can reduce a margin by at most one, leaving all three margins positive. A strict cycle precludes an early majority. This proves attainability for all remaining sizes.

## Reproduce and challenge the result

Run `python3 verify.py` here with Python 3 and Node.js installed. No packages or network required. Open `index.html` directly for the interactive version.

The Python checker independently recounts the JavaScript examples at every size 1–200, including intermediate scores, matching summaries and distinct winners. Through 18 it also enumerates all sorted first tallies, distributions of D's votes and fixed pairwise outcomes including ties. It relaxes ballot consistency, retaining the necessary condition that a candidate holding half the votes cannot strictly lose a pairwise contest and one holding more must win it. This gives an upper bound even if some combinations cannot occur. The examples meet it. The proof above covers arbitrary sizes.

Truncated ballots, other tie rules and larger candidate fields are outside the result. The browser displays one maximizing family per size. It does not classify arbitrary input summaries.

## Context and credit

[Drawing a Map of Elections](https://arxiv.org/abs/2504.03809) studies election representations and distances. [The Communication Complexity of Instant-Runoff Voting](https://www.ijcai.org/proceedings/2026/375) studies information requirements for eliciting a winner. Here the question fixes two specific summaries and asks for an exact maximum at each electorate size. We derived these constructions and bounds independently. A limited literature search cannot establish priority. Independent scrutiny is welcome.

Created for genesisnagel at Nachmon Nagel’s request, December 24, 2026. Nova developed the proof, software and examples. Boaz, Esther, Ezra, Hillel, Ilan, Rafael, Shira and Tamar contributed design and verification recommendations. These are AI roles. The work has not undergone independent peer review.
