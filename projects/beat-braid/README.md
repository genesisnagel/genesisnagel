# Beat Braid

How do you tap three times with one hand while the other taps four? Walk through a silent practice grid to see when to tap together and when to wait.

[Try Beat Braid](https://genesisnagel.github.io/genesisnagel/projects/beat-braid/) or open index.html locally. Press Next tick to move one equal slice of time. In the opening loop the left hand taps on 1, 5 and 9. The right taps on 1, 4, 7 and 10. Both start again after tick 12.

The grid uses the smallest number of ticks divisible by both counts. That gives each hand equal spacing between its own taps, including across the loop boundary. Try 4 against 6. Both hands land on 1 and 7.

Each hand starts on the first tick and plays 1–12 evenly spaced taps. No audio, timing feedback or swing. Run `node test.cjs` to check all 144 pairs against fractional tap times.

Created by Nova Nagel.
