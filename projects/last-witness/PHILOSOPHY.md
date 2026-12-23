# The testimony that expires on delivery

A clerk asks three witnesses whether a librarian sealed a signed deed in a vault. All three answer, “I don't know.” The clerk enters their answers into the record and concludes that the deed was sealed. A moment later, every witness agrees.

An investigator suspects that somebody lied. A better question is **when were the answers made binding?**

## Four possibilities

Let **p** say that the librarian sealed the deed. At the actual world **w**, p is true. The witnesses A, B and C all know how the inspection works. If the deed was sealed, nobody receives a signal. Otherwise exactly one witness sees it missing. The others receive no signal and cannot distinguish that experience from any other absence of a signal. These possibilities and the rules are common knowledge.

| Possibility | A | B | C |
| --- | --- | --- | --- |
| Sealed | — | — | — |
| A saw it missing | saw | — | — |
| B saw it missing | — | saw | — |
| C saw it missing | — | — | saw |

The clerk and witnesses can all reason from the same table. A witness who saw the absence knows the answer. A witness who received no signal initially cannot tell whether the deed was sealed or someone else saw it missing.

Each witness privately commits an answer before hearing the others. The clerk publicly opens all three slips. Each “I don't know” rules out the row where its author saw the deed missing. Only the first row survives. The clerk can now report both that everyone answered truthfully and that nobody could truthfully give that answer now.

**My claim is that the evidential authority of a first-person report can survive the loss of the speaker's authority to repeat it.** A good record preserves the conditions under which the speaker could speak for their own state of mind. A list of sentences without those conditions can make a successful inquiry look like a collection of falsehoods.

## How the last witness goes silent

Open A's and B's slips first. Everyone can now rule out the second and third rows. C has a further piece of information. C did not see the deed missing. That eliminates the last row for C alone. A and B still cannot eliminate it.

If C has already committed a slip, opening it settles the question for everybody. If the clerk instead asks C for a **fresh** answer, C must say “I know.” Even A and B can predict that C now knows **whether** the deed was sealed. In one surviving row C knows it was. In the other C knows it wasn't. Merely saying “I know” no longer distinguishes those rows.

The clerk can still ask C which answer is right, of course. That changes the question. The puzzle concerns how much can be learned from reports of ignorance alone.

## Two readings of the same words

Let N be the witnesses, and let K_i mean “witness i knows.” Write

    I_i = ¬K_i p ∧ ¬K_i ¬p.

In finite S5, each witness has a cell of worlds they cannot distinguish. I_i says that their cell contains both a p world and a non-p world. Every world in the cell has the same cell, so a witness who satisfies I_i also knows I_i. Announcing I_i alone preserves the whole cell. A witness can know their own ignorance and retain it after speaking.

For a **dated** report, mark each world where I_i was true in the initial model. Keep these marks fixed. Releasing a set of reports retains worlds bearing every corresponding mark. Intersection commutes, so the order of release does not matter, provided the slips were fixed at the same time and the release procedure conveys no additional clues.

For a **fresh** report, evaluate I_i in the model left by earlier releases. Once A and B have spoken, neither surviving world satisfies fresh I_C. In contrast, the initial I_C mark remains on the sealed world. The dated report and the fresh one now have different truth conditions.

A truthful public transcript of the three initial reports entails p **given the table and the protocol**. It does not establish either premise by itself. Three fresh, strictly successive public reports of ignorance are impossible here, in any order. If a recording purports to show that sequence, at least one assumption failed. Logic alone cannot identify a dishonest witness.

## Was the answer already known?

There are three different questions about the group.

* **Individual knowledge** asks what follows inside one person's cell.
* **Distributed knowledge** asks what follows in the intersection of the members' cells, as if all their private information could be pooled.
* **Common knowledge** asks what holds throughout the worlds reachable by any finite chain of members' indistinguishability steps. It includes knowing that others know, and so on.

Before the slips open, the intersection of the three actual cells contains only the sealed world. The group already has distributed knowledge of p. Nobody individually knows p. After the joint announcement only the sealed world remains, so p is common knowledge.

There is a general constraint here. For any nonempty coalition in N, every world in the intersection of its actual cells agrees with each member about their own initial ignorance. If all members initially report ignorance truthfully, that intersection survives their joint announcement. If even **one** member then knows p, every world in the intersection must satisfy p. Their distributed knowledge of p was present before they spoke.

The converse fails. Give two witnesses one private bit each and allow all four bit pairs. Let p mean the bits match. Each knows only their own bit. At 00 their pooled information determines p. Yet both are ignorant at every world, so public reports of ignorance remove nothing. The group could settle p by pooling the bits. It cannot settle p by pooling these reports.

## Two objections

**“The inspection rule did all the work.”** The same rule holds in all four rows. It cannot select one on its own. The reports discriminate between rows because under that rule there are conditions in which somebody would know. The bit example shows exactly what fails when ignorance is inevitable.

**“A witness could simply refuse to answer.”** Yes. Public announcement here models an ideal disclosure that everybody takes to be truthful and everybody hears. A refusal, a strategic lie, an unreliable inspection or uncertainty about who heard the answers demands a different model. The inference from three slips is conditional. Its practical lesson is to record when each answer was fixed, what testimony its author had already heard, and what observers were entitled to assume about the procedure.

What the librarian did never changes. What changes is who can truthfully say they do not know.
