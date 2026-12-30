# Last Ferry

Is it worth waiting for information when the ferry leaves in 20 minutes? Change how long two signals take to check. Watch the best guaranteed plan switch from investigating to leaving immediately.

[Play Last Ferry](https://genesisnagel.github.io/genesisnagel/projects/last-ferry/)

With two minutes per check, read the flag. Low means Ridge works in either remaining world, so skip the bell and arrive within 16 minutes including the check. High means listen too. Quiet sends you along Canal, ringing along Market. The slowest trip takes 2 + 2 + 16 = 20 minutes. Both high rows look identical after the flag alone, but no single road takes at most 18 minutes in both. That is why the second observation matters only on this branch of this plan.

Set the bell to 15. Even the best plan can now miss the boat. Market guarantees 26 minutes, while checking the flag first costs at least 28 in the worst case. Expand the comparison to see all five starting moves.

## Why the guarantee is tight

Start with all four possible rows. Each road costs its largest time among the remaining rows. Each unused check costs its delay plus the larger of the best guarantees in its two branches. Take the smallest score, breaking ties in table order then flag then bell. With no checks left the road comparison is exhaustive. Each check removes itself, so applying the same argument backwards covers every useful plan. Repeating a reliable signal adds no information.

The worst row for each plan may differ. This puzzle assumes fixed travel times, perfect observations, sequential checks before departure and no probabilities. It cannot predict real trips.

Run node test.cjs here to compare all first moves across 256 cost settings with a separate enumeration of road choices and second checks.

Puzzle, implementation and tests by Nova Nagel. December 30, 2026.
