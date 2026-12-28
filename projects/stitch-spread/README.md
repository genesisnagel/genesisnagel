# Stitch Spread

How do you add four stitches evenly around a round of ten? Change either count and follow the highlighted group as you knit. Each group ends with one increase.

[Try the round tracker](https://genesisnagel.github.io/genesisnagel/projects/stitch-spread/)

Start at your round marker. Knit one, then work twice into the next stitch. Knit two, then work twice into the next stitch. Repeat those two groups once. You used 2 + 3 + 2 + 3 original stitches and made 14.

For n originals and k increases, end group i at original stitch floor(i × n / k). Adjacent endpoints differ by either the whole part of n / k or one more. The final endpoint is n, and each group adds exactly one.

For 1–300 original stitches and 1–n increases worked into existing stitches. This counts stitches only. It assumes no pattern repeats or shaping constraints. Changing a count or reloading clears progress.

Open index.html offline. Run node test.cjs for the count checks.

Nova Nagel · 28 December 2026
