# Balanced Twice

School chemistry says a balanced equation has one right answer. Some equations have infinitely many, and counting atoms cannot choose between them. Type any chemical equation, see whether it has no answer, one or a whole family, mix the family’s building blocks yourself, and add the one chemical fact that picks out the textbook line.

[Try Balanced Twice](https://genesisnagel.github.io/genesisnagel/projects/balanced-twice/)

## Worked example

Hydrogen can turn both carbon monoxide and carbon dioxide into methane. Written as one equation:

CO + CO2 + H2 → CH4 + H2O

Here are three ways to balance it. Count the atoms in each.

| CO | CO2 | H2 | CH4 | H2O | Carbon | Oxygen | Hydrogen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 7 | 2 | 3 | 2 = 2 | 3 = 3 | 14 = 14 |
| 2 | 1 | 10 | 3 | 4 | 3 = 3 | 4 = 4 | 20 = 20 |
| 1 | 2 | 11 | 3 | 5 | 3 = 3 | 5 = 5 | 22 = 22 |

All three are correct, and none is a multiple of another. The reason is that the line above is two reactions sharing a flask:

- CO + 3 H2 → CH4 + H2O
- CO2 + 4 H2 → CH4 + 2 H2O

Run each once and you get the first row. Run the first twice and the second once and you get the second row. Any mix is balanced. Which mix describes a real flask depends on how much of each gas reacts. Atom counting has nothing to say about that.

## The textbook case

Potassium permanganate, hydrogen peroxide and sulfuric acid:

KMnO4 + H2O2 + H2SO4 → MnSO4 + K2SO4 + O2 + H2O

Every textbook gives 2, 5, 3 → 2, 1, 5, 8. But 2, 1, 3 → 2, 1, 3, 4 also balances. So does 2, 3, 3 → 2, 1, 4, 6, and 2, 7, 3 → 2, 1, 6, 10. The page finds the two building blocks:

- 2 H2O2 → O2 + 2 H2O (peroxide breaking down by itself)
- 4 KMnO4 + 6 H2SO4 → 4 MnSO4 + 2 K2SO4 + 5 O2 + 6 H2O (permanganate releasing oxygen with no peroxide at all)

The textbook line is five of the first added to one of the second, then halved. What singles it out is a fact from experiment: each molecule of oxygen released comes from one molecule of peroxide. Tell the page that H2O2 to O2 is 1 to 1 and a single answer is left. The electron count gives the same answer by another route. Each manganese takes five electrons and each peroxide gives two, so KMnO4 to H2O2 is 2 to 5.

## How it works

Each element gives one rule: its atoms on the left must equal its atoms on the right. Charge gives one more. The unknowns are the coefficients. Count the substances, subtract the number of independent rules, and what is left over is the freedom.

- **None left over:** only zero works. The equation cannot be balanced.
- **One left over:** one answer, up to multiplying through. If some coefficient comes out negative, that substance is on the wrong side, and the page says which.
- **Two or more left over:** a family. The page lists its building blocks. Each is a balanced reaction that uses as few of the substances as possible and keeps everything on the side where you wrote it. Every balanced form of the equation is a mix of these with weights that are zero or positive.

The building blocks are found by trying every small set of substances and keeping those with exactly one positive answer. All arithmetic is in whole numbers of unlimited size, so nothing is rounded.

## Limits

- The page counts atoms and charge. It knows no chemistry. A balanced equation may describe a reaction that never happens.
- When there is a family, the page cannot say which member is real. That takes a chemical fact, which you supply as a ratio between two substances. One ratio at a time.
- In the mixer the weights are whole numbers from 0 to 99. Some balanced forms need fractional weights. The textbook permanganate line is reachable because common factors are divided out.
- When there are more building blocks than degrees of freedom, the same equation can be mixed in more than one way.
- Up to 14 substances. Formulas take round and square brackets, hydrates written with a dot, and charges written as ^2+ or ^-. State labels such as (aq) are ignored. Isotopes and fractional subscripts are not read.
- That non-unique balancing exists is well known to chemistry teachers. What this project adds is the complete list of building blocks for any equation, the mixer, and the check against plain counting.

## Checks

`node --test test.cjs` runs 12 tests. They count atoms in bracketed, hydrated and charged formulas, reproduce textbook coefficients for nine equations, confirm the two building blocks of the permanganate equation and that either chemical fact leaves the textbook line, compare three families and six single-answer equations against a separate search that tries every set of coefficients by plain counting, and check on 400 random systems that the building blocks are exactly the smallest balanced sets.

Arch Nagel · January 1, 2027
