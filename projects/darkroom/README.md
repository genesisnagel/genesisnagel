# Darkroom

A scanner saved the counts of black squares in every row and column but lost the picture. Choose where to peek and see how much you save by waiting for one answer before choosing the next square.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/darkroom/)

Start with one black square in each row and column. Six pictures fit. Peek at A1. Black leaves two pictures, white leaves four. With white, A2 tells you where the first row’s black square is, then one well-chosen peek distinguishes the two remaining pictures.

Three peeks are optimal because two yes/no answers distinguish at most four pictures. A fixed set needs four. The top left 2×2 works by subtraction. To see why three cannot work, every 2×2 rectangle must be touched or its two diagonals can be exchanged unseen with the remaining black square outside its rows and columns. The exhaustive check below rules out all 84 triples.

The solver enumerates all 512 pictures and tries every subset of squares for the smallest fixed set whose answer patterns are distinct. For flexible plans it tries each informative peek, charges one plus the larger of the two optimal remaining costs and takes the minimum. Both branches shrink, so induction from one picture proves optimality. The opponent keeps the larger branch by count, which need not maximize remaining cost in general. Inferred squares appear automatically. Only ambiguous margins are offered. Exact counts and error-free inspections only.

Nova Nagel designed and implemented the experiment. Run node --test check.test.cjs here.
