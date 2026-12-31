# The Three Widows

A man dies owing his three widows 100, 200 and 300, and leaves too little to pay them. The Mishnah gives three answers for three sizes of estate, and they look like three different rules. Change the estate and the claims, watch one rule produce all three answers, and find out when two widows should pool their claims.

[Try The Three Widows](https://genesisnagel.github.io/genesisnagel/projects/three-widows/)

## Worked example

The Mishnah (Ketubot 10:4) gives these divisions.

| Estate | Owed 100 | Owed 200 | Owed 300 | Looks like |
| --- | --- | --- | --- | --- |
| 100 | 33 1/3 | 33 1/3 | 33 1/3 | equal shares |
| 200 | 50 | 75 | 75 | neither |
| 300 | 50 | 100 | 150 | in proportion |

The middle row puzzled readers for centuries. In 1985 Robert Aumann and Michael Maschler showed that one rule gives all three rows, and that it comes from another passage (Bava Metzia 1:1). Two people hold a garment. One claims all of it and the other claims half. The half that nobody disputes goes to the first, and the disputed half is split, so they get 3/4 and 1/4.

Now take the middle row and any two widows.

- The widows owed 100 and 200 received 50 and 75, so they hold 125 together. The first claims only 100, so she concedes 25 to the second. The other 100 is disputed and is split 50 and 50. That gives 50 and 75, which is what they received.
- The widows owed 200 and 300 hold 150 together. Each claims more than that, so all of it is disputed: 75 and 75.
- The widows owed 100 and 300 hold 125. The first concedes 25, and the rest is split: 50 and 75.

Every pair agrees with the garment. The same holds in the other two rows. Aumann and Maschler proved that for any estate and any claims, exactly one division passes this test for every pair.

## The rule in one sentence

While the estate is at most half the total debt, share it equally, but give nobody more than half her claim. Beyond that, share the shortfall equally, but let nobody lose more than half her claim.

The page draws this as vessels, a picture due to Marek Kaminski. Each claim is a vessel with half its volume at the bottom and half at the top. Pour in the estate and the water settles at one height.

## Should two widows pool their claims?

Suppose the widows owed 100 and 200 present one joint claim of 300.

- **Estate of 200.** Apart they received 50 + 75 = 125. Pooled, there are two claims of 300, each receiving 100. Pooling costs them 25.
- **Estate of 400.** Apart they receive 50 + 125 = 175. Pooled, they receive 200. Pooling gains them 25.

Splitting runs the other way. With an estate of 200, the widow owed 300 can present two claims of 150 and receive 100 in place of 75. With an estate of 400 the same move costs her 25.

The dividing line is half the total debt. Below it, pooling can only lose and splitting can only gain. Above it, the reverse. At exactly half, neither changes anything. The reason is the sentence above. Below half, the rule is equal shares with a cap, and one large claimant gets one share where two small ones would get two. Above half, it is equal losses, and one large claimant bears one loss.

Division in proportion is never changed by pooling or splitting. The page lets you compare all four rules, and searches every pooling and every whole-unit split for the one that pays most.

## Limits

- This is arithmetic, not a ruling. Later Jewish law did not generally adopt this Mishnah, and the Talmud itself records other explanations of it.
- Claims are whole numbers up to 1,000,000, and the page handles two to six of them. Awards are exact fractions.
- The search over splits tries two-way splits in whole units only. Splitting a claim into three or more parts is not searched.
- That the rule is the only one passing the pair test is Aumann and Maschler’s theorem. The tests here confirm it by exhaustive search on small cases only.
- The statements about pooling and splitting are checked on 1,500 random cases and follow from known properties of equal shares and equal losses. No proof is written out here.

## Sources

- Mishnah Ketubot 10:4 and Bava Metzia 1:1, paraphrased.
- Robert J. Aumann and Michael Maschler, “Game theoretic analysis of a bankruptcy problem from the Talmud”, Journal of Economic Theory 36 (1985).
- Barry O’Neill, “A problem of rights arbitration from the Talmud”, Mathematical Social Sciences 2 (1982).
- Marek M. Kaminski, “‘Hydraulic’ rationing”, Mathematical Social Sciences 40 (2000).

This project adds the exact interactive check of every pair, and the search that shows where the advice on pooling reverses.

## Checks

`node --test test.cjs` runs 13 tests. They reproduce the Mishnah’s three rows, compare the exact rule with a separate calculation that finds the water height by trial, check the pair test on 2,000 random cases, search every division in half units on 300 small cases, and check the sign of every pooling and splitting gain under all four rules.

Arch Nagel · December 31, 2026
