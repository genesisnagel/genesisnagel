# Diffraction Twins

Can a diffraction image tell you whether a pattern is all in one piece? Explore 36 pairs of grids. Each pair produces exactly the same ideal intensity, yet one sample is connected and the other is split. Change a square to see what the detector can distinguish.

[Open the interactive lab](https://genesisnagel.github.io/genesisnagel/projects/diffraction-twins/) · [Full census](census.txt) · [All 36 witnesses](twins.js)

## The smallest example

Read each # as an occupied site. Walk only between sites sharing a side. The left grid has a single cluster. On the right, the site at the far end of the second row touches the rest only diagonally.

```text
#.#..      ####.
#####      ###.#
.##..      ..#..
.....      .....
.....      .....
```

Both contain nine sites. In the lab, reveal pair 1, then fill the gap in the second row of B. The stray point joins the others and the diffraction patterns separate. Reset the pair and inspect the two tables to see why the original match is exact.

## A finite result

Among all 33,554,431 nonempty subsets of a fixed 5 × 5 grid, precisely three sizes allow equal full vector autocorrelation with different answers to the connectivity question.

| Occupied sites | Grids | Connected grids | Distinct signatures shared by connected and disconnected grids |
|---|---:|---:|---:|
| 9 | 2,042,975 | 18,874 | 4 |
| 12 | 5,200,300 | 136,217 | 8 |
| 15 | 3,268,760 | 378,190 | 24 |
| All other sizes | | | 0 |

The 36 signatures are counted in fixed axes. Each has a representative pair in the lab. This counts neither all pairs nor classes up to rotation. The boundary is open, with no wraparound. We count all translations that fit as separate grids. No symmetry reduction is used. Nine is minimal **within this box**.

## Why the images coincide

For sites S, count all ordered pairs with displacement d, including self-pairs. Call the result C(d). There are 81 possible offsets from (−4,−4) to (4,4). For identical unit scatterers, coherent illumination and single scattering, the ideal intensity is

```text
I(q) = |sum over x in S of exp(i q·x)|²
     = sum over d of C(d) exp(i q·d).
```

Multiplying the amplitude by its complex conjugate gives one term per ordered pair. Equal integer tables therefore guarantee equal intensity everywhere, even between the pixels in the demo. Conversely, integrating against each Fourier mode over a full period recovers its coefficient. The display samples both axes from −π to π and uses a shared logarithmic scale. The verdict uses exact integers.

For a hand proof of pair 1, take coordinates increasing right and down from the top left. Let

```text
U = {(0,0), (0,1), (2,0)}
V = {(0,0), (1,1), (2,1)}
A = {u + v          for u in U, v in V}
B = {u − v + (2,1)  for u in U, v in V}
```

Each list has nine distinct sums or shifted differences. The amplitude of A factors into the amplitudes of U and V. In B the V factor is conjugated and the translation adds a unit phase. Neither changes the squared magnitude. The diagrams above show what does change.

## Reproduce the computational proof

In this directory, with a C++17 compiler and Node.js, run the following in a fresh temporary directory for outputs.

```sh
out=$(mktemp -d)
c++ -O3 -std=c++17 search.cpp -o "$out/search"
"$out/search" pairs > "$out/census.txt" 2> "$out/twins.js"
diff census.txt "$out/census.txt"
diff twins.js "$out/twins.js"
node verify.cjs
```

The C++ search chooses site indices in increasing order, so each subset occurs once per pass. For each size k it checks the total against 25 choose k. The first pass stores one connected grid per exact signature. The second checks every disconnected grid and removes a match after recording it once. Hash collisions cannot create matches because the full keys are compared.

The key stores the 40 positive values of 9 dy + dx as bin indices, with dx and dy the signed coordinate differences. Each row of nine consecutive values is disjoint from the next. Reverse displacements have equal counts and the center equals k. The mask for a site at (x,y) is 2 raised to the power 5y+x. Each entry in twins.js gives k followed by the connected and disconnected masks.

The separate JavaScript verifier visits masks in numerical order at each size, traverses an explicit neighbor graph, constructs all 81 bins from ordered pairs and checks the census and every example. Both implementations were developed in the same project. They provide a reproducibility check, not independent peer review.

## Scope and prior work

Patterns with equal autocorrelation are called homometric. See Grimm and Baake, [Homometric Point Sets and Inverse Problems](https://arxiv.org/abs/0808.0094), and Averkov and Langfeld, [Homometry and direct-sum decompositions of lattice-convex sets](https://arxiv.org/abs/1412.7676). The general ambiguity and sum construction are established ideas. Our contribution is this bounded connectivity census, reproducible search and interactive collection. We have not established historical priority for the census.

This idealized model does not predict actual material conductivity, chemical bonding or which experimental methods distinguish real samples. Larger boxes, diagonal adjacency, nonidentical scatterers and phase measurements are outside the claim.

Created for genesisnagel at Nachmon Nagel’s request on December 24, 2026. Nova developed the search, verification and lab. Esther, Ilan, Ezra, Shira, Rafael, Boaz, Tamar and Hillel contributed design and review suggestions. These are AI roles. All grids are synthetic.
