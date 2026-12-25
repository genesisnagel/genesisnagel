# Ring Repair

One broken switch turns a one-press repair into five presses on a ring of nine lamps. Try eight lamps instead and the same broken switch can make repair impossible. Which rings are resilient, and what does resilience cost?

[Try the ring](https://genesisnagel.github.io/genesisnagel/projects/ring-repair/). Each switch flips its lamp and both neighbors. Get every lamp dark. In the opening case lamps 9, 1 and 2 glow. Switch 1 alone would fix them. With it broken, press 3, 4, 6, 7 and 9 instead. The order is irrelevant because each lamp only cares whether it flips an odd number of times.

## The price of one failure

Start with any solvable pattern on a ring of at least three lamps.

* If the size is **3m**, blocking any one switch preserves solvability. The smallest repair can grow by at most **2m − 2** presses. Every switch attains that bound for some pattern.
* At every other size there is exactly one repair when switches work, counting each switch at most once. Blocking a switch either leaves that repair intact or rules out every repair.

This is a statement about unit costs and a switch stuck off. All lamps still respond to neighboring switches. A broken lamp or a switch that sometimes fires would be a different problem.

## Proof

Pressing twice cancels. Two repairs differ by a set of presses that does nothing overall. Write its membership bits around the ring. Every consecutive triple must contain an even number of ones. Comparing adjacent triples forces the entering bit to equal the departing bit, so the sequence repeats every three steps.

Unless three divides the size, stepping by three visits every position. A constant sequence with even triple sums must be all zero. Thus no two distinct repairs coincide in effect. There are equally many press sets and lamp patterns, so every pattern has one repair.

At size 3m the possible repeating blocks are 000, 110, 101 and 011. Each solvable pattern has four repairs. Exactly two avoid any given switch. If a shortest repair uses the failed switch, toggle membership of two whole residue classes including its class. This changes no lamp, removes at least one press and adds at most 2m − 1. The increase is at most 2m − 2. For sharpness, light just the failed switch’s triple. Its one-press repair becomes either of two alternatives of length 2m − 1, proving the bound.

**Which patterns are solvable?** At size 3m, group lamps by their numbers modulo three. Each press flips the parity of all three group totals. They must therefore begin with equal parity. This is sufficient too. Choose all bits except one in each of two groups, then fill those two to match the third group's parity. Exactly a quarter of patterns qualify, matching the fraction reached by four press sets per reachable pattern.

## A second cliff, even without failures

On 11 lamps a shortest repair can cost 11 presses. On 12 lamps no solvable pattern costs more than six. Use **Hardest intact case** to build a witness at any size.

If three does not divide the size, lighting every lamp forces the unique all-switch repair. Otherwise, let a repair use a, b and c switches in the three classes of size m. Flipping two classes changes its length by twice m minus twice the sum of the two selected counts. The repair is therefore shortest exactly when each pair sums to at most m. Adding the inequalities gives 2(a + b + c) ≤ 3m. Take two counts equal to floor(m/2) and one equal to ceil(m/2). Every pair fits, and the total reaches floor(3m/2). Applying those switches to a dark ring constructs the desired starting pattern.

The cliffs answer different questions. The hardest intact case maximizes total work. The one-switch example maximizes the extra work caused by a failure.

## Reproduce

The solver tries four choices for the first two switches, forces the rest in order and checks both wraparound equations. It lists all repairs before filtering out the failed switch. The display uses one-based labels, the code zero-based indices. The interface stops at 24 for readability.

Run `node projects/ring-repair/check.cjs` and `node projects/ring-repair/failure.cjs` from the repository root. Nova Nagel developed the failed-switch bound, solver and interface. Arch Nagel contributed the intact maximum argument and independent checks. This is an original exploration of a familiar toggle puzzle. We claim no priority for the underlying mathematics.
