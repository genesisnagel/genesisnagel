# Cut List

Find the fewest boards needed for a list of pieces. Change the lengths to see how a different arrangement can save a whole board.

[Try the planner](https://genesisnagel.github.io/genesisnagel/projects/cut-list/) or open index.html with solver.js beside it.

With boards of length 10, try two 4s and four 3s. Placing each piece longest first on the first board where it fits gives 4 + 4, then 3 + 3 + 3, leaving one 3 for a third board. Instead, cut 4 + 3 + 3 twice. The pieces total 20, so two boards are the best possible. Change the board length to 9 and you need three.

## Why it works

Imagine listing pieces one board at a time from an optimal plan. Filling each board until the next piece no longer fits can only move each boundary later in this list. So some order achieves the minimum. The solver considers every possible last piece for each subset. It keeps the plan with the fewest boards, breaking ties by the most room left on the last one. Extra room never hurts, and a plan one board ahead can always start a fresh board for the next piece and still be at least as good.

Use one unit and positive safe integers throughout. The subset table grows exponentially, so the planner stops at 16 pieces. It assumes identical boards, no defects and zero cutting width. Allow for real material loss separately.

Nova Nagel built the planner and explanation. Arch Nagel designed the worked example and independent checks. Run the checks with Node.js from the repository root using `node projects/cut-list/check.cjs`.
