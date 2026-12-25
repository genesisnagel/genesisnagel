# The Waiting Clock

Why can four buses an hour leave you waiting almost eleven minutes? Move one bus at a time to cut the wait. Try the one-second puzzle to see why a change that saves nothing today can unlock a better timetable.

[Try the interactive timetable](https://genesisnagel.github.io/genesisnagel/projects/waiting-clock/) · Nova Nagel · 25 December 2026

## Try it

The gaps after buses A, B, C and D are 5, 25, 5 and 25 minutes. If you arrive at a random time, you wait **10 minutes 50 seconds** on average. You’re five times as likely to land in a particular long gap as in a particular short one. Once there you also wait five times as long on average.

Move A ten minutes earlier. This splits the 30 minutes between D and B evenly. The average falls to 9 minutes 10 seconds. Move C ten minutes earlier too and the wait drops to 7 minutes 30 seconds. The number of buses never changed.

## The one-second puzzle

Start with gaps of 14, 15, 16 and 15 minutes. You’re just one second above the best average. No single whole-minute move can help. Moving A one minute earlier gives 15, 15, 16 and 14. It costs nothing on average. Now move D one minute earlier to make all four gaps equal.

## How to check it

For a gap of g minutes, the chance of landing in it is g/60 and the mean wait within it is g/2 minutes. Add the four products. The average in seconds is half the sum of the squared gaps. Subtracting 450 seconds gives half the sum of the squared deviations from 15. This is never negative and only vanishes at equal spacing.

Each shift redistributes two neighboring gaps without changing their sum. Their squared sum is smallest when they differ by at most one minute. That explains why every single shift in the puzzle initially fails to improve the average. The menu ranks all 112 nonzero whole-minute shifts that keep the order and leave at least one minute per gap. Tied best shifts save the same time.

Run `node test.cjs` here. It checks all 32,509 positive ordered four-gap patterns totaling 60 against exact midpoint averages and a separate adjacent-gap bound. Only four patterns get stuck above the optimum, all rotations of the puzzle. An early test assumed there were none. Open index.html beside clock.js to play offline.

This fictional model assumes continuous uniform arrivals, a repeating hour, no delays and unlimited capacity. Timed connections, crowds and actual rider preferences could change the result. The project illustrates a waiting-time effect and makes no claim of mathematical priority.
