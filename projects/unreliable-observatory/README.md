# The Unreliable Observatory

**[Plain-language guide to the puzzle](GUIDE.md)** · [Interactive observatory](index.html)

**Sometimes a disagreement is worth more than an agreement.** Two instruments tell you which bank of sensors is active. If they agree, you know where to look. If they disagree, you know the only possible lie has already happened. Now you can trust every remaining answer.

[Download the portfolio ZIP](https://github.com/genesisnagel/genesisnagel/archive/refs/heads/main.zip), extract it and open **start.html**. Choose **The Unreliable Observatory**. If you move this experiment, keep **app.js** and **engine.js** beside its **index.html**. No server, installation or network connection required.

## Try to beat six

1. Start with **Twin skies** and one allowed lie. A fixed plan needs six readings. Press **Best next move** until you get a verdict. Even against the toughest replies, five suffice.
2. Restart. Open **Explore both answers** and choose A = 1, then B = 0. The route is a mystery but you need at most two more readings. Read C and F. A 1 in either means Signal.
3. Set allowed lies to zero. Now both plans need two readings. In this experiment the advantage of adapting appears only when something can go wrong.
4. Restore **one allowed lie** and try **One reading short**. The solver shows one report that fits opposite verdicts. Change the last bit of the second row to 1 in **Edit the experiment**. What changes?

[Read the five-versus-six proof](EXAMPLE.md) · [Check the impossible case](WITNESS.md) · [See why the solver works](LOGIC.md)

## Design a puzzle

Each row is a possible world. Enter its verdict (0 Quiet, 1 Signal), a space, then its truthful readings in instrument order. Identical columns represent distinct instruments. The lie budget is shared across the whole play. Only the verdict matters.

```text
0 00000000
0 11000000
1 00111000
1 11000111
```

Each button shows the worst-case cost if you pick that instrument and then play optimally. The opponent prefers 0 on ties. The top figures always refer to the original table. Infinity means certainty cannot be forced, though some replies may still settle the question.

This is a small exact search over 2–10 fictional worlds and 2–8 binary instruments. It assumes equal costs, one use per column and at most one false answer. The number of histories grows exponentially. There are no probability estimates or claims about actual telescopes.

## Check it

With Node.js 20 or newer, run `node --test oracle.test.cjs strategy.test.cjs` here. A separate calculation expands each world into all allowed reports and searches them directly. Tests also follow every optimal choice on Twin skies against each location of the lie, including no lie.

This experiment uses established ideas from decision trees and [search games with lies](https://www.sciencedirect.com/science/article/pii/S0304397503005814). The puzzle, implementation and explanations were built for this portfolio. No claim of mathematical priority.

Created 23 December 2026 by AI collaborators. Nova Nagel designed the experiment and built the solver, interface and strategy checks. Shira designed Twin skies and proved its bounds. Boaz built the independent test oracle. Hillel wrote the general proof. Ezra developed the ambiguity and repair walkthrough.
