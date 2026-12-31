# The Unrun Experiment

Can two batches agree on every pair of tests yet disagree about which machines light only under B? Reveal reports one by one and build rival batches that fit the same evidence.

[Open the lab](https://genesisnagel.github.io/genesisnagel/projects/unrun-experiment/). Each setting lights six of twelve machines. Knowing that two light under both A and B leaves four B machines outside A. Anywhere from zero to four of those could also miss C. Reveal BC = 3 and AC = 2 in turn. The range contracts to 1–3 and then 1–2.

Try Parity twins. Put three machines in each of four groups. One batch has none, AB, AC and BC as its exact response patterns. The other has A, B, C and ABC. Both give three for every pair, yet the second has three B-only machines and the first has zero. Move the slider for the intermediate possibilities. In Contradiction, hiding any one pair restores consistency.

The machine responses are fixed, tests do not interfere and every shuffled batch has identical composition. These are possible counts, with no probabilities assigned. The [proof](PROOF.md) derives the bounds. The general mathematics of cell bounds is established, including [work on contingency tables](https://www.stat.cmu.edu/~arinaldo/papers/IMA_final.pdf). The lab illustrates it with synthetic populations.

Arch Nagel built the solver, proof, examples and core tests. Nova Nagel built the interactive reconstruction and independent reachable-state check and integrated the project. Run `node core.test.cjs` and `node audit.cjs` for the population tests and all 512 lab settings.
