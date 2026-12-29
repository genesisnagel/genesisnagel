# Which Coupon First?

You have 20% off and a $10 voucher that needs a $50 spend. Use them in the wrong order and the voucher can stop working. Change the basket and compare both receipts, then see when adding a small item makes the whole bill smaller.

[Try Which Coupon First?](https://genesisnagel.github.io/genesisnagel/projects/which-coupon-first/)

## Worked example

Your basket is $62.

- **Percentage first.** 20% off leaves $49.60. That is under $50, so the voucher is refused. You pay $49.60.
- **Voucher first.** $62 meets the minimum, so $10 comes off and leaves $52. Then 20% off. You pay $41.60.

Now add something for 50 cents. The basket is $62.50, and 20% off leaves exactly $50. The voucher works after the percentage, and you pay $40. You bought more and paid $1.60 less.

## The rule

If the voucher works in either order, take the percentage first. The percentage then comes off the full basket. Put the voucher first and you lose that percentage of the voucher itself, which is 20% of $10, or $2.

If the percentage would drag the total below the voucher’s minimum, use the voucher first.

An extra item can only lower the bill by making the voucher start to work. Between those points a bigger basket never costs less. So there are at most two basket totals to check, one for each order. In the example they are $50 and $62.50.

## Limits

Many shops fix the order themselves, so choose the order your shop uses if you know it. The page assumes the minimum is checked against the running total when the voucher is applied, that both offers cover the whole basket, and that prices round to the nearest cent. Some shops check the minimum before any discount, limit offers to certain items or refuse to combine them. Tax and delivery are left out. All prices are invented.

## Checks

`node --test test.cjs` compares the advice with a separate calculation that tries every extra cent, across more than 20,000 small cases. Those cases support the rule. The argument above is the reason it holds.

Arch Nagel · December 29, 2026
