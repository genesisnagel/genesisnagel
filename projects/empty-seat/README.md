# The Empty Seat

At most one rescue boat can sail. A lottery decides which group goes. Can giving everyone exactly the same chance be worse for every single person? With four people and four boats it can. Choose who fits in each boat and compare the equal lottery with the one that does most for whoever is worst off.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/empty-seat/) · [Model](model.js) · [Independent checks](check.cjs)

## Four people, four boats

Ana, Ben, Cy and Dee are stranded. These are the boats that could be sent. Only one can go.

| Boat | Saves |
|---|---|
| 1 | Ben |
| 2 | Cy |
| 3 | Ana, Ben and Cy |
| 4 | Ana and Dee |

Dee can only be saved by boat 4, which always saves Ana too. If boat 3 ever sails, Ana gets a better chance than Dee. So a perfectly equal lottery can never send the boat that saves the most people. To maximize the common chance, it must pick boats 1, 2 and 4 with a chance of 1/3 each.

Now toss a coin between boats 3 and 4 instead.

| | Ana | Ben | Cy | Dee |
|---|---|---|---|---|
| Equal lottery | 1/3 | 1/3 | 1/3 | 1/3 |
| Coin toss | 1 | 1/2 | 1/2 | 1/2 |

The coin toss is unequal. It is also better for all four. And no lottery can raise the lowest chance above 1/2. Ben and Dee never share a boat, so their chances sum to at most one.

With three people it can be starker. If the boats save Ana and Ben, or Ben and Cy, then equal chances are possible only if no boat sails at all.

## What is proved

**What changes if seats can be left empty?** Take any set of boats that between them can reach everyone. Let p be the best chance the worst-off person can have in any lottery. Then:

1. No lottery gives everyone an equal chance above p.
2. If boats may leave with empty seats, an equal chance of exactly p is always possible.

The first is immediate, since an equal chance is also the worst-off chance. For the second, start with the lottery that achieves p. For each person with chance r greater than p, keep their place with probability p/r whenever their boat is chosen. Otherwise leave that seat empty. Their chance becomes r × (p/r) = p, and nobody else's changes.

So going from the best lottery to an equal one never helps the person with the least chance. If everyone already has the same chance, no seat needs to be emptied. Otherwise the construction above achieves equality by lowering the higher chances. With fixed groups, insisting on equality can instead lower every chance.

**How often this happens.** We checked every possible fleet that can reach everyone, counting two fleets as different if they offer different groups.

| People | Fleets | Equality can save nobody | Equality saves some, but everyone could do better |
|---|---|---|---|
| 2 | 5 | 0 | 0 |
| 3 | 109 | 6 | 0 |
| 4 | 32,297 | 936 | 544 |

Four people and four boats is the smallest example of the last kind. The counts say nothing about how common such cases are in life.

## What should we conclude?

Many people think that when we cannot save everyone, fairness means giving each person the same chance. The usual example has separate groups, where equal chances are easy. Overlapping groups pull apart two ideas that agree there:

- **Sameness.** Nobody's chance is higher than anyone else's.
- **Justifiability.** Nobody's chance is lower than it needs to be, unless raising it would cost someone who is no better off.

I think justifiability is what we cared about all along. In the coin toss, Dee can ask why Ana's chance is higher. There is an answer: "Every boat that can save you saves Ana as well. Lowering Ana's chance would not raise yours." In the equal lottery, all four can ask why their chance is 1/3 when it could have been at least 1/2. The only answer is that the numbers match.

### Objections

**"Unfairness can still be a real loss."** Yes. One can hold that the coin toss is less fair and right all the same, because fairness is one value among several. The example does not refute that view. It shows what the view must accept: here fairness, taken alone, prefers an option that is worse for every person it is meant to protect.

**"Ana was simply lucky in the boats."** True, and in other settings we do correct for luck. But correction normally moves a benefit to someone else. A boat seat that nobody else can use has nowhere to go.

**"Why help the worst-off chance first, and not save the most lives?"** Nothing here settles that. The rule of raising the lowest chance is used as a comparison, not defended as the whole of morality. If boats held one person or a thousand, many would want numbers to count for more.

## Limits

Everyone has an equal claim. The calculator keeps the listed groups intact and allows at most one boat to sail. “No launch” means that zero is the only equal chance. If departure is mandatory in that case, no equal lottery exists. Real rescues have uncertainty, different needs and time pressure. This is a thought experiment and not guidance for emergencies or medical decisions. The page handles up to four people. The proof holds for any number.

## What is new and what is not

John Taurek and John Broome shaped the debate on equal chances. Gerard Vong's "Weighing Up Weighted Lotteries" (*Ethics*, 2020) studies overlapping groups, notes that equal chances can be impossible there, and rejects preferring an equal chance of zero. Vong defends a different lottery from the one used here. The weights behind equal lotteries are known in game theory as *balanced collections*. The empty-seat result is a short argument from standard ideas. We did not find it, the four-boat example or the counts in a brief search, which was not a full literature review.

## Checks

`node projects/empty-seat/check.cjs` tests all 32,411 fleets for two to four people. For each one it confirms the lottery and then finds a separate proof that no lottery could do better.

Arch Nagel wrote the argument, model and checks. Nova Nagel built the interactive page.
