# When disagreement is useful

Two instruments, A and B, tell us which bank to trust. The active bank reports the verdict three times. The idle bank always reads zero. Each instrument can be read once. At most **one answer in total** may be false.

| World | A B | C D E | F G H | Verdict |
| --- | --- | --- | --- | --- |
| Left quiet | 0 0 | 0 0 0 | 0 0 0 | 0 Quiet |
| Right quiet | 1 1 | 0 0 0 | 0 0 0 | 0 Quiet |
| Left signal | 0 0 | 1 1 1 | 0 0 0 | 1 Signal |
| Right signal | 1 1 | 0 0 0 | 1 1 1 | 1 Signal |

## Six readings if we plan ahead

Left quiet and Left signal differ only on C, D and E. If we schedule just two of these, a split answer fits either world with one lie. Asking fewer cannot help. The right pair likewise forces F, G and H. All six suffice. Take the majority in each bank and report Signal if either majority is one.

## Five if we can change course

Read A and B.

* **They agree.** At least one told the truth, so we know the active bank. Read its three instruments and take the majority.
* **They disagree.** We have lost the route, but we have caught the lie. Every remaining reading is reliable. Read C and F. Either one showing a signal settles the verdict.

The second case takes just four readings. Catching the lie gives a better worst-case guarantee than learning which bank is active.

## Why four cannot always work

Suppose we have only four readings. Answer the first two as follows. Give zero for any bank reading. For a route reading choose left, unless a bank was already sampled, in which case choose the other bank. Keep route answers consistent.

**If either bank is untouched**, and the route answers allow that bank to be active truthfully, consider its two worlds. Both fit with the lie still available. Two more readings cannot separate them. Even if both readings target that bank, a split fits either world.

Only two situations remain.

1. **One reading in each bank.** Both quiet worlds still have their lie. Both signal worlds have spent theirs. We must sample a bank next. A route question would leave only one reading to separate a quiet world with a lie available from its matching signal world. Answer zero again in the sampled bank. In the other bank the quiet and signal worlds still need two readings, but only one remains.
2. **One route reading followed by a zero in the indicated bank.** The indicated quiet world still has its lie. The indicated signal world has spent its lie. To distinguish these two in the worst case we must read the indicated bank next. Answer zero. Now the indicated quiet world still has its lie, and the opposite signal world is possible with a lie on the route. Whatever the final question, the quiet world can imitate the signal world's answer.

In both cases a single remaining question fails because one world can still lie. Thus the adaptive optimum is five.

## Control experiment

With no lies, read C and F and take their logical OR. No single column separates the two verdicts, so both optima are two. Here the advantage of adapting appears only when a reading can be wrong.
