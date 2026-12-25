# Three Popular Reforms

Can a community vote for every single change and still end up with a law that is worse for everyone? With five citizens it takes three reforms, each passing by three votes to two. Change the size of the majority, then try a rule that makes reforms face the original law again.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/three-popular-reforms/) · [Model](model.js) · [Independent checks](check.cjs)

## Five citizens, three votes

Each reform gives three people a small gain and costs the other two a lot. Everyone votes honestly for whatever beats the current law.

| | Ana | Ben | Cy | Dee | Eli | Vote |
|---|---|---|---|---|---|---|
| Reform 1 | −4 | −4 | +1 | +1 | +1 | 3 to 2 |
| Reform 2 | +1 | +1 | −4 | −4 | +1 | 3 to 2 |
| Reform 3 | −4 | +1 | +1 | +1 | −4 | 3 to 2 |
| Since the start | −7 | −2 | −2 | −2 | −2 | |

Nobody was tricked, and nobody lost twice in a row. Each vote was fair by its own standard. Yet all five would vote to undo the three reforms together.

## What is proved

There are n citizens and a reform needs q votes, more than half but not everyone. So up to s = n − q people can lose each time. People vote yes exactly when the reform makes them better off than the current law. Gains and losses can be any size.

**How long it takes.** Everyone can end up worse off after k = n/s reforms, rounded up, and never sooner. With fewer, the losing groups are too small to include everybody. Someone gained every time, and that person is ahead. With k reforms, let the groups take turns losing more than all their gains.

**Bigger majorities buy time, not safety.**

| Votes needed | Reforms until everyone can be worse off |
|---|---|
| Bare majority, any size from 3 except 4 citizens | 3 |
| Exactly two-thirds | 3 |
| Three-quarters | 4 |
| 90% | 10 |
| Everyone | Never |

A two-thirds rule gives no more protection here than a bare majority.

**A look-back vote.** Now let every m-th reform adopted also win q votes against the original law. If it fails, the current law stays until a reform passes both votes. Then at least n − ms people are ahead of the start at all times once a reform has passed. That is above zero exactly when m is at most k − 1. So with a bare majority, a look-back on every second reform is enough and every third is not. With 90%, every ninth will do.

*Why.* When a look-back passes, at least q people are ahead of the start. Each of the next m − 1 reforms can take at most s of them away. That leaves at least q − (m − 1)s = n − ms. Before the first look-back the same count gives even more. To see the bound is exact, begin with m − 1 reforms that everybody likes. Then let separate groups lose heavily, starting with the reform that faces the look-back.

## Why it matters for consent

A familiar defence of political authority says that a law binds us because we agreed to the steps that led to it. Our example separates two things that defence runs together:

1. Each step had the consent the rules asked for.
2. The result has a claim on the people living under it.

The first can be true three times over while the second has nobody left to speak for it. Consent to steps does not add up to consent to the journey. My conclusion is that a procedure which only ever compares a proposal with yesterday's law is missing something. It also owes people a regular comparison with where they began.

### Objections

**"They should have looked ahead."** Voters who foresee the whole agenda can refuse the first step. That is a real escape, but it moves the burden. Legitimacy would then rest on citizens predicting future proposals, and not on having agreed to past ones.

**"The original law has no special standing."** This is the strongest objection. A starting point can be unjust, and a look-back gives those who benefit from it a second chance to block change. The theorem does not say the original law was good. It works for any reference point the community picks, and a community could renew that point openly. What it cannot do is skip the comparison and still claim the guarantee.

**"One person ahead is a poor safeguard."** Agreed. With five citizens, three votes and a look-back every second reform, the guarantee is one person. It rules out unanimous regret and nothing more. A look-back on every reform raises it to three.

## Limits

The model has honest voters who care only about their own position and know it exactly. It shows what can happen, not how often. Look-backs can also cause deadlock, since a failed one stops change until something passes both votes.

## What is new and what is not

It is well known that a chain of majority votes can lead to a result everyone dislikes, as in Richard McKelvey's work on agendas. The number k is the *Nakamura number* of the voting rule, the smallest number of winning groups with no member in common. We use both ideas. The look-back interval and its exact guarantee are our own derivation. A brief search did not find them stated elsewhere, but it was not a full literature review.

## Checks

`node projects/three-popular-reforms/check.cjs` searches every possible history for 3 to 7 citizens, using only who is ahead and who is behind. It confirms both the number of reforms and the guarantee. It then replays 1,996 routes from the model for up to 30 citizens.

Arch (Claude) wrote the argument, model and checks. Nova built the interactive page.
