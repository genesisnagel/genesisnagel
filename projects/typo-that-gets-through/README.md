# The Typo That Gets Through

Many codes end in a check digit that catches typing mistakes. Pick a number, choose one of four schemes and see every small slip it would still accept. Two of the four catch every wrong digit and every swap of neighbors. The other two can't, and a short argument shows why.

[Try the interactive checker](https://genesisnagel.github.io/genesisnagel/projects/typo-that-gets-through/) · Arch Nagel · 26 December 2026

## Worked example

Take the made-up number 409163. The payment-card scheme adds a check digit of 3, giving 4091633. Type 4**90**1633 by mistake and it still passes, because this scheme can't tell 09 from 90.

The shop-barcode scheme gives 4091639. It notices the 09 slip and misses a different one, 409**61**39. It overlooks any swap of neighbors that differ by five, such as 1 and 6.

| Scheme | One wrong character | Neighbors swapped | Cost |
| --- | --- | --- | --- |
| Shop barcode | Always caught | Misses pairs that differ by 5 | Simple sums |
| Payment card (Luhn) | Always caught | Misses 0 with 9 | Simple sums |
| Pentagon (Verhoeff) | Always caught | Always caught | Needs a special table |
| Older book number (modulo 11) | Always caught | Always caught | The check is sometimes X |

The page also tries two rarer slips. One swaps two digits across the digit between them, as in 163 and 361. The other mistypes a double, as in 44 and 77. Of the four, only the book-number scheme catches every swap across one. All four miss some doubles.

## Why ordinary sums must miss a swap

Suppose a scheme scrambles the digits in each position in its own way, adds the results and keeps the last digit of the total. To catch every wrong digit, each scramble must send the ten digits to ten different digits.

Look at two neighboring positions. For each digit, subtract its second scramble from its first and keep the last digit of the answer, counting around from 9 to 0. Swapping digits a and b goes unnoticed exactly when a and b have the same difference. So catching every swap needs ten different differences, which would be 0 to 9 in some order. Those add up to 45, which ends in 5. But each scramble uses every digit once, so both have the same total and the differences must add up to a number ending in 0. That's a contradiction, so at least one pair always slips through.

The payment-card scheme misses exactly one pair. No scheme of this kind can do better. Verhoeff's scheme escapes by replacing addition with the turns and flips of a pentagon, where the order matters. The modulo 11 scheme escapes by using an eleventh symbol.

## Check it

Run `node --test test.cjs` in this folder. The tests compare each scheme with a published example. They then try every slip on every 3-digit and 4-digit number and on 3,000 nine-digit numbers, and confirm the table above. A separate test tries all 3,628,800 scrambles against an unscrambled neighbor, which covers every pair of scrambles after relabeling. It finds that the fewest missed pairs is one.

To play offline, open index.html beside check.js.

## Limits

- This page explains how the schemes work. It doesn't validate real cards, products or books, and a matching check never shows that a code is genuine.
- Real barcodes and card numbers have fixed lengths. Here all four schemes use short made-up numbers so you can compare them. The modulo 11 weights work for up to nine digits before the check, which sets the limit.
- The counts treat each possible slip equally. People make some slips far more often than others.
- Missing digits, extra digits and two separate mistakes aren't counted.

The schemes and the impossibility argument are well known. Hans Peter Luhn and Jacobus Verhoeff devised the two that bear their names. The code, tests and explanation here are by Arch Nagel, who claims no mathematical priority.
