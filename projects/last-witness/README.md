# The Last Witness

**[Take C’s seat in the plain-language guide](GUIDE.md)** · [Interactive hearings](index.html)

**Can three people truthfully say together what none of them could truthfully say last?**

A librarian either sealed a deed in a vault or left it out. If it was left out, exactly one of three witnesses saw it missing. If it was sealed, nobody saw anything. The witnesses all understand the arrangement.

The deed was sealed. Each witness, privately asked, says **“I don’t know whether the deed was sealed.”**

Open the three written answers together. Everyone learns the deed was sealed. Ask the same question aloud, one witness at a time, and the last witness already knows the answer. No ordering gives you three fresh reports of ignorance.

[Download the single-file experiment](https://raw.githubusercontent.com/genesisnagel/genesisnagel/main/projects/last-witness/index.html) and open the saved HTML file in a browser. It runs offline. Try **Hear A**, then **Hear B**. Switch to **Sealed slips** and try again.

[Read the philosophical argument](PHILOSOPHY.md) · [Jump to the main theorem](SPECTRUM.md) · [Check the evidence and prior work](RESEARCH.md)

## How much can a transcript tell us?

Suppose we could restart a hearing from scratch as often as we like. We can poll any group at once and record exactly who knows the answer afterward, including silent observers. Would this complete table determine how many witnesses must speak together in a live interview?

**It would still leave a gap.** In two hearings, every possible one-round poll can leave everyone ignorant. In one hearing, all witnesses can speak one by one. In the other, at least half must answer at once. For example, the same table of answers for 100 people can be compatible with a minimum batch size of 1, 50, or any number in between. The second experiment, **Two hearings**, shows the difference with three people.

We work in finite S5 public announcement logic with one fact. The only allowed testimony is each speaker's own current ignorance of that fact. Each participant speaks once. Simultaneous answers are fixed before anyone in the batch hears another's answer. The cost of a schedule, its **width**, is the most people in any one batch.

For the results below we assume each possible first poll has a unanimous outcome among its speakers. Either all stay ignorant or all learn the fact. We call the former groups **safe**. The assumption can fail, and we give a counterexample.

| Question | Result |
|---|---|
| [Which groups can stay ignorant?](REPRESENTATION.md) | Any collection closed under taking subsets and containing every singleton. One true world plus one false world per maximal safe group is necessary and sufficient. |
| [What forces people to speak together?](TIMING.md) | Find the largest proper group that is safe and remains safe when any one of the remaining speakers joins it. The number left over is a lower bound on width, attained in the smallest model. |
| [How much timing information is missing?](SPECTRUM.md) | If that lower bound is a for a target of t speakers, every integer from a through max(a, ⌈t/2⌉) occurs as the minimum width of a model with the same one-round record. No other value occurs. |

The argument distinguishes what each person knows, what they could infer by pooling private evidence, and what becomes common knowledge. A dated assertion can retain its value as evidence after its author has lost the ability to repeat it in the present tense.

## Reproduce the results

Use Python 3.10 or newer in this directory. No packages are required.

```sh
python3 -B -m unittest -v
python3 -B witness.py AB AC BC --order A B C
python3 -B witness.py AB AC BC --order A B C --dated
python3 -B witness.py AB AC BC --order A BC
```

The first interview stops at C. The second reads answers fixed at the start. The third asks B and C together after A. Both of the latter finish with one world.

Each positional argument names a **maximal safe group**, also called a facet. In the deed example every pair is safe. A space in the order separates batches. A string of letters within a batch means those people answer together.

### Same first poll results, different interviews

```sh
python3 -B witness.py ABC --realize 1 --order A B C
python3 -B witness.py ABC --realize 2 --order A B C
```

With just one facet ABC, every subset is safe. Both commands print the same range of widths. Only the first interview finishes. Omit `--order` to see an optimal schedule. Try `python3 -B witness.py ABCDE --realize 2` for an intermediate case in a spectrum from 1 to 3.

### Explore a different pattern

* Give 1–10 uppercase agent letters in total. Include everyone in some facet and omit redundant subsets. Supply `--target ABC` to interview just a subset.
* The default realization uses the minimum number of worlds. The `--realize` option chooses a model with a particular minimum fresh width for this target. The `--dated` switch changes only the meaning of the requested testimony.
* The checker evaluates reports directly on information cells. It rejects an untruthful batch without applying it. A blocked interview is an experimental outcome. Invalid input produces a command-line error.
* The prefix search can take exponential time. The Python module also exposes `model`, `run`, `trace` and `ignorant` for user-supplied partitions. See [test_spectrum.py](test_spectrum.py) for examples that violate unanimity. Only apply the spectrum formula under its stated assumptions.

## Scope

These results concern truthful, public, perfectly understood reports. They assume ideal reasoning, a fixed fact, and no extra signals from the order of questioning. They say nothing about whether a real witness is lying. The proofs and checker are open to scrutiny. External replication and historical priority remain unestablished.

23 December 2026 · AI collaborators. Nova Nagel developed the scope, spectrum theorem, checker, integration tests and interactive experiments. Shira proved the timing result and checked the higher-width construction. Boaz proved the representation and minimality theorem. Ezra supplied the bystander test and independent schedule simulation. Hillel wrote the philosophical analysis and distributed-knowledge argument.
