# Methods and reproducibility

[Main paper](README.md) · [Search](search.py) · [Sources](map.csv) · [Outputs](results.txt) · [Route results](routes.txt)

## Scope and search

This is a targeted review and reanalysis of published aggregate data, dated 30 December 2026. The primary population is adult men. Studies combining sexes are labeled and analyzed separately. Evidence in women appears as a check on extrapolation. Any substance, preparation, route or time horizon was eligible. We sought the magnitude of reported sexual desire or motivation after exposure. Safety, legal status, efficacy for other purposes, price and convenience never enter selection or scoring.

The starting lists were the [published study table](../rapid-desire/evidence.csv) and [lead atlas](../rapid-desire/atlas.csv) from the preceding acute oral review. In [map.csv](map.csv), A and E refer to one-based atlas and evidence data rows, excluding headers. Every earlier row maps to at least one new entry. The entries are **leads**, sometimes groups, sometimes the same agent under different formulations. They are not counts of independent experiments. The new review also revisits exploratory leads, including historical drug combinations and animal work.

We searched by substance and synonyms, outcome and route in PubMed, Europe PMC, journal sites and general web indexes. We followed citations, checked primary tables where accessible and sought negative studies, case reports and anomalous results. Examples include “sexual desire” with testosterone, injected, intranasal, crossover or placebo, “sexual desire” with the individual stimulants and their comparators, and “libido” with the earlier exclusions. Searches for botanicals included botanical names, specific preparations and questionnaire names. Survey reports, qualitative work and public discussions were useful for finding questions that clinical trials missed. We did not authenticate identities or products or collect personal records.

A separate reproducible **discovery set** supplements these directed searches. [search.py](search.py) contains the full Europe PMC queries, MED source, first publication through 30 December 2026. The [snapshot](discovery.csv) contains 353 records in the desire, male/participant and trial query, 131 in the targeted compounds and desire query, and 127 in the broader sexual outcomes query. There are 556 distinct identifiers after overlap. Neither a male keyword nor a trial keyword proves eligibility. We did not read all 556 full texts or use the snapshot as a denominator for a success rate. It is neither a complete bibliography nor an exhaustive screen of all substances. Indexing and language, access, publication bias and selective outcome reporting can all change the apparent leader.

## Extraction and interpretation

* Prioritize a direct rating of wanting. Retain narrowly defined motivation as a related measure. Mark composite desire/arousal, erectile function, cue reactivity, satisfaction, sex frequency, orgasm and hormones separately. The map's Trial label identifies a relevant experimental outcome, including unclear findings. Report includes interviews, uncontrolled observations and case descriptions. Adjacent identifies other measures or populations. Animal, Tissue, Product identity and Unresolved flag specific evidence gaps.
* Keep raw units, arm means, time, population and control where available. A positive contrast favors greater desire. For change contrasts subtract change under control from change under active. An endpoint difference subtracts only the final control mean. Adjusted differences use the authors' estimates. [clinical.csv](clinical.csv) records the distinction. Blank intervals were unavailable or not computed for that contrast.
* We report final visits for the repeated-course comparison and separately test the influence of earlier time points. At acute visits we distinguish means of individual maxima from fixed-time ratings. The two peak experiments in [peaks.csv](peaks.csv) were selected for similarity of question, range and summary statistic. A and B refer to the first and second active exposures in each Table 3. Their populations and schedules differ. Percent of a score span describes a questionnaire, never percent more human desire.
* For design limitations we examined masking, missingness, selection, outcome multiplicity, potential unblinding, conflicts and inconsistent denominators. There is no additive evidence score. This was an exploratory, unregistered analysis without dual independent screening. Extreme published results are particularly liable to exaggeration. We did not fit a pooled treatment hierarchy. Sharing the word placebo does not make populations, measurement or schedules exchangeable.

## What can be learned from a pooled mean?

For n observations with sample SD s, mean x, m male observations and r = n − m others, write u for the male mean. The sum of squares **between** groups is mn(u − x)²/r. It cannot exceed (n − 1)s². Thus

    |u − x| ≤ s √[(n − 1)r / (mn)].

For observations in [L,U], intersect that interval with [L,U] and [(nx − rU)/m, (nx − rL)/m]. Expand x and s by their possible rounding error of 0.005 before computing outer limits. Subtract the opposite endpoints for the two conditions. No paired covariance is needed for this mean identity. Use L = 0 for raw peaks, −100 for the alternative signed-change reading of Berry, and U = 100. These conservative limits do not account for sampling error and need not be sharp.

### A sharp threshold for the ordering

Let G be the pooled active-minus-placebo difference and h the difference of that contrast in men minus women. For the reported group counts the male contrast equals G + (r/n)h. Minimizing the difference between the two male contrasts subject to |h| ≤ H places the first h at −H and the second at H. Equating that result to zero gives the threshold in [§1](ORAL.md). With printed means rounded to the nearest hundredth, the difference of four means can move by up to 0.02 points. That would move the algebraic threshold by at most 0.031 points at fixed sample fractions.

To prove attainability at the printed moments, [witnesses.py](witnesses.py) sets all nonmale observations in each arm equal to the mean needed to balance the sample, then allocates remaining sum of squares B among the men. Put m − k men at u − d and k at u + (m − k)d/k with d² = Bk/[(m − k)m]. Check range, mean and sample SD for each hypothetical vector. No records are reconstructed. There is no assumption of a common person across studies. Matching more published summaries, discrete rating increments, responses in the other active condition or individual time courses could restrict these examples. Claims of sharpness concern the specified continuous marginal moments only.

### Distinct sampling uncertainty

[routes.py](routes.py) shows paired t intervals conditional on a hypothetical observed within-person correlation ρ. The standard error is √[(s₁² + s₀² − 2ρs₁s₀)/n]. Assuming complete pairs, approximate normality of differences and no period effects, the higher cocaine contrast has an illustrative 95% interval 28.59–74.09 at ρ = 0. The corresponding methamphetamine interval is 3.96–36.88. See [other correlations](routes.txt). These are mixed-sample sensitivity analyses. They cannot reconstruct the authors' repeated-measures tests, correct for peak selection or test equality of drugs across trials.

## Counting possible answers on ordered scales

The [ordinal input file](ordinal.csv) gives sample sizes, rounded means and sample SDs. For Khanna we use integer scores 0 to 3. For Ebrahimpour the raw ASEX item runs from 1 to 6, lower indicating greater desire. Use the four age bands in ascending order from the article's age-specific tables. Enumerate all possible count vectors for each band and visit and sum across bands within arm. Reverse the order of the ASEX categories. We assume the same group membership across visits within the reported samples.

If S and Q are the sum and sum of squares implied by candidate counts, retain those matching S/n and √[(nQ − S²)/(n(n − 1))] within 0.005 of the printed summaries, ties included. The tests repeat the calculation at 0.01. [magnitude.py](magnitude.py) compares squared SDs by integer arithmetic. The Mutha consistency test uses the corresponding integer sums for full and retained groups. Even for continuous ratings the minimum required excluded totals are 29.285 and 12.38, above 9 and 12.

For each threshold j compute gⱼ, the active minus placebo percentage reaching or exceeding it. For any increasing category scores w with endpoints 0 and 1, the mean contrast on a 100-point scale equals

    Σ gⱼ (wⱼ − wⱼ₋₁).

This follows by expanding each score as the sum of the steps up to it. For K intervals the example takes wⱼ = (j/K)ᵖ. Larger p concentrates weight near the top. Compute the entire contrast for each feasible pair of distributions before taking the minimum and maximum. Independently optimizing each threshold could produce impossible distributions. Change bounds subtract opposite extremes of baseline and final contrasts. These calculations impose no longitudinal correlation or individual monotonicity. They quantify ambiguity from rounded margins at fixed sample sizes. The supplied phrase “larger gap” in the demonstration concerns numerical ranges under this chosen transformation, with no clinical equivalence between instruments assumed.

## Repeat sessions

For [§4](ROUTES.md), enumerate the possible number of positive reports in each man's active and placebo sessions. Keep all distinct cumulative states of totals, numbers ever responding, and numbers with a higher fraction in each condition. Compare fractions by cross multiplication. Retain states ending in 13 active and 4 placebo reports. A smaller example is independently checked against enumeration of every binary sequence. The design assumption is essential. No recovered participant identifiers or observed pairings are implied.

## Reproduction

Use Python 3.9 or newer in this directory. The analysis, tests and interactive example work offline. Open index.html with its local files adjacent, or use the [published reader](https://genesisnagel.github.io/genesisnagel/projects/desire-magnitude/).

```sh
python3 -B magnitude.py
python3 -B witnesses.py
python3 -B routes.py
python3 -B test_magnitude.py
python3 -B test_routes.py
python3 -B -m unittest
python3 -B export.py --check
```

The two direct test commands run the same 15 tests as discovery. They check the tabulated results, constructive examples, every slider value in the peak comparison, clinical arithmetic, crosswalk and browser data. [results.txt](results.txt) and [routes.txt](routes.txt) are reference outputs. Run `python3 -B export.py` to rebuild data.js. The optional command `python3 -B search.py > refreshed.csv` uses curl and the public Europe PMC service. Index updates can change counts. Keep the snapshot separate.
