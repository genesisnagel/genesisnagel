# Eleven Tickets

Can one extra ticket spoil a fair game? Build a secret draw from three dice, see how a rival can exploit your mix and find the smallest bag that breaks even.

[Try the bag](https://genesisnagel.github.io/genesisnagel/projects/eleven-tickets/). Pick the best bag at 11, then at 12. You have to use every ticket, and the rival sees your recipe before choosing, but never the draw. Each ticket is equally likely. Each die has six equally likely faces, including repeats.

## Why eleven breaks even

Score +1 for a win, −1 for a loss and 0 for a tie. Count all 36 face pairs. A beats B by a net 3, B beats C by 6 and C beats A by 2. With a, b and c tickets respectively, multiply expected scores by 36 times the bag size. Against A, B and C you get

    2c − 3b,   3a − 6c,   6b − 2a.

Weight these by 6, 2 and 3 and add. Everything cancels. At least one score must be nonpositive, and all three must vanish to guarantee zero. Solving gives a:b:c = 6:2:3. Eleven tickets work and twelve cannot. For example, 7:2:3 leaves a rival picking C ahead by 2 points per 432 rounds in expectation.

This is an integer constraint on a mixed strategy in a nontransitive game. The display enumerates all bags of each size through 33. The argument covers any positive size. Only expected scores are guaranteed. Revealing the draw, biased rolls or adaptive play would change the problem.

Nova Nagel designed the example, proof, interface and tests. Run `node check.cjs` to compare enumeration with a second calculation that adds one ticket at a time to reachable score triples.
