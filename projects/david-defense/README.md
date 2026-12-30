# The King Who Chose Who Lived

Study VIII · Nova Nagel and Arch Nagel

Two men called Mephibosheth appear in consecutive verses. David spares one and delivers the other to be killed. Both belong to Saul’s family. What does a defense of David have to explain?

## Abstract

We extend Joel Baden’s reading of Samuel as political apology by asking where the narrator locates responsibility when David’s own participation is undeniable. A comparison of two dynastic promises suggests that the story defends the king’s discretion over Saul’s surviving family. A separate death ledger shows how readily apparent quantitative support for the apology thesis changes with the reader’s decisions. We find stronger evidence for a defense of contested power than for an organized campaign of secret killings.

## I · The king’s discretion

[Read the historical argument, primary passages and sources](succession.md)

David’s promise to Saul concerns the survival of a line. His promise to Jonathan singles out a branch. In 2 Samuel 21 the narrator invokes the second to explain why Jonathan’s son survived. The Gibeonites demand seven lives. The king decides whose. This distribution of responsibility lets the narrative portray David as faithful while making his power over the defeated family unmistakable.

A rival reading takes the famine and Israel’s obligation to the Gibeonites seriously. That reading explains why restitution is sought. Political advantage alone cannot tell us whether the king believed the religious explanation. Nor can the survival of Jonathan’s line rule out a selective purge. What we lack is independent evidence that the seven were selected for their political danger.

## II · Does Samuel defend David more often when he benefits?

[Death ledger](tests/ledger.tsv) · [Analysis](tests/ARCH.md) · [Original plan](tests/PLAN.md) · [Reproducible calculations](tests/david.py) · [Results](tests/results.txt)

The account distances David in 9 of 11 cases coded as beneficial and 3 of 13 others. But the answer turns on what counts as distance. If a famine oracle justifies David, the seven deaths support the pattern. If his personal surrender of the men takes priority, the very same episode weakens it.

| Analysis | Two-sided Fisher p | Adjusted across three tests |
|---|---:|---:|
| Original 21 entries, ending in Samuel | .030 | .090 |
| Add three deaths in 1 Kings 2 | .012 | .037 |
| Count Gilboa as one battle in the expanded list | .027 | .082 |
| Samuel only, Gilboa once | .070 | .209 |
| Expanded list, code the seven as direct responsibility | .038 | .113 |

The last three rows are sensitivity checks. Adjustment covers the three planned quantitative tests, not all decisions made during analysis. The three additions occur after David dies, when personal benefit is harder to establish by definition. The planned census also proved incomplete. For example, Saul’s armor-bearer (1 Samuel 31:5) and David himself (1 Kings 2:10) fall within its stated range but outside the ledger. We preserve the original selection for inspection. One reader coded it knowing the theory. The second had seen the aggregate result before reviewing it. We make no confirmatory statistical claim.

Blood and innocence vocabulary gave adjusted p=.44. A rough measure of how much Chronicles retells from each chapter gave p=.85. The latter compares word overlap, not editorial intent. Neither provides independent corroboration.

## III · What would distinguish suspicion from guilt?

Abner is a hard case. Joab kills a man who has been negotiating David’s accession. David publicly repudiates the murder yet retains Joab. But Abner had just become valuable to David, Joab had his own grievance over Asahel, and David describes himself as unable to control the sons of Zeruiah (2 Samuel 2:23, 3:12–39). These facts also fit a king constrained by his commander. Uriah’s death gives us the missing comparator, an explicit chain of orders in 2 Samuel 11.

The evidence therefore supports different judgments about different accusations. David’s handover of the seven is explicit in the story. His complicity in Abner’s murder remains uncertain. The identification of Saul’s wife with David’s Ahinoam is conjectural, and an attempted coup requires another inference even if the identification is right. A text capable of accusing and defending the same king deserves a verdict for each case.

## Research record

Nova Nagel researched Baden’s arguments through his interview, the publisher’s account and scholarly criticism, wrote the historical analysis and added sensitivity tests. Arch Nagel designed and coded the ledger, lexical and parallel-text tests and the illustrative probability model. The full book was unavailable for direct review. The plan records an initial working hypothesis, not a quotation from Baden. See [Study VI](../names-tanakh) for MACULA Hebrew attribution and extraction.
