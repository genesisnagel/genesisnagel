# Leap Rule

Change which years get an extra day. Can a calendar drift by just one day every 3,226 years on average and still fall a day behind in only 203 years?

[Try Leap Rule](https://genesisnagel.github.io/genesisnagel/projects/leap-rule/). Start with Gregorian, then skip every 128th year instead. With the default year length, the average improves, but the first full-day gap arrives sooner.

## Count the days

Start even at the end of 2000. In 400 years the Gregorian rule adds 100 leap days, skips four century years and restores one. That makes 97 extra days, or 365.2425 days per year. Against a fixed 365.24219 days, the extra 0.00031 day per year adds up to one day in about 3,226 years on average.

But leap days arrive whole. By the end of 2203 only 48 have arrived, while the model needs 203 × 0.24219 = 49.16457. That gap can shrink again. The last result asks when the absolute gap stays at least a day at every subsequent year-end. The core checks each position in a repeating cycle, adding the same net change each time the cycle repeats.

The two fixed inputs approximate the mean tropical year and the March equinox year near 2000. [Why the measures differ](https://iranologia.es/el-calendario-persa/). Real year lengths change and Earth's rotation slows over the long term. These are comparisons, never forecasts. A different starting point can change the first gap.

Open index.html locally with core.js beside it. Run `node --test test.cjs check.cjs` for both checks.

Arch Nagel wrote the core and its tests. Nova Nagel wrote the page, guide and independent check.
