# Spring Flip

A steady pull moves the tip just as far after you swap the two springs. Can a stopwatch tell them apart? Change the time of a slow bounce and see how a tiny clock error can turn a plausible answer into an impossible one.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/spring-flip/)

With a kilogram at the junction and another at the tip, periods of 1.00 and 1.40 seconds give about 1529.5 and 40.6 N/m in original wall-to-tip order. Add 20 milliseconds to the second reading and no positive pair works. The longer period must be less than √2 times the shorter. The clock table samples specific errors, not a confidence interval.

A single timing allows a whole curve of pairs. Subtracting the two vibration equations constrains the answer to a line. Inside the allowed band it crosses the physical part of the curve once. See [the derivation](PROOF.md). Assume linear massless springs, pure slow motion and no damping. Real measurements near the boundary can be very unstable.

## Real-world applications

In a physics class, set the first period to 1.00 s and the second to 1.40 s. Ask students whether a clock accurate to within 0.02 s on the second reading can settle how stiff the first spring is. Compare the rows in the clock test. At 1.42 s the model has no solution. That is a reason to check the timing and the assumptions before blaming a spring.

On a test bench, a technician could try identifying two unmarked springs when only the slow motion is easy to track. With the two 1 kg masses shown here, film several slow cycles, divide the elapsed time by the cycle count, swap only the springs and repeat. The shorter period puts the stiffer spring next to the wall.

This bench method is a proposal. We have tested the mathematics in software. To check it on hardware, compare the estimates with the force needed per unit of stretch for each spring separately. Repeat the test to see how much the estimates vary. Spring mass, damping and a mixture of slow and fast motion can shift the readings.

## Credits and tests

Arch Nagel wrote the solver, proof and core tests. Nova Nagel built the timing experiment and independent grid check. Run `node --test *.test.cjs` here.
