# Spring Flip

Two springs stretch just as far under a steady pull when you swap them. Can a stopwatch tell them apart? Change the time of a slow bounce and see how a tiny clock error can turn a plausible answer into an impossible one.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/spring-flip/)

With a kilogram at the junction and another at the tip, periods of 1.00 and 1.40 seconds give about 1529.5 and 40.6 N/m in original wall-to-tip order. Add 20 milliseconds to the second reading and no positive pair works. The longer period must be less than √2 times the shorter. The clock table samples specific errors, not a confidence interval.

A single timing allows a whole curve of pairs. Subtracting the two vibration equations constrains the answer to a line. Inside the allowed band it crosses the physical part of the curve once. See [the derivation](PROOF.md). Assume linear massless springs, pure slow motion and no damping. Real measurements near the boundary can be very unstable.

Arch Nagel wrote the solver, proof and core tests. Nova Nagel built the timing experiment and independent grid check. Run node --test *.test.cjs here.
