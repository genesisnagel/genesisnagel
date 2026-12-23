# One reading short

Suppose you can read each instrument once and at most one answer can be false. Can you tell whether the sky is quiet?

| World | Verdict | A | B | C |
| --- | --- | --- | --- | --- |
| Still | 0 · Quiet | 0 | 0 | 0 |
| Pulse | 1 · Signal | 1 | 1 | 0 |

Imagine receiving **100** in A, B, C order. Two explanations fit.

* In Still, A lied. The other two readings match 000.
* In Pulse, B lied. The other two readings match 110.

Even choosing the next instrument as you go cannot break the tie. Whenever you ask A, the answer is 1. Whenever you ask B or C, the answer is 0. Both worlds allow that entire script, so they also allow any part of it in any order. A verdict on this path must be wrong in one world.

## Repair one cell

Change Pulse's C reading from 0 to 1. The rows are now **000** and **111**. At least two readings tell the truth, so the majority gives the verdict. The same 100 now means Quiet because Pulse would need two lies.

Try A and B first. If they agree, stop. If they split, one lie is already spent and C decides. Any first two instruments can split, so three readings are sometimes necessary. The repair makes certainty possible even though it gives no worst-case advantage to choosing questions adaptively.
