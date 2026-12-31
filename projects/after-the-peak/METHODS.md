# What the published numbers force

[Paper](README.md) · [Try the examples](https://genesisnagel.github.io/genesisnagel/projects/after-the-peak/) · [Paired calculations](paired.py) · [Integer counts](counts.py)

This is a targeted evidence review and secondary mathematical analysis of published summaries. No individual records were obtained. Every individual row in the examples is constructed. A **sharp bound** below means that no narrower bound follows from the stated inputs alone, because numerical examples attain its endpoints. It does not imply that either example resembles the original records.

## Reading the evidence

On 30 December 2026 we searched indexed literature and available full texts. Searches included PubMed records, publisher sites, PubMed Central and citation leads. Combinations included male orgasm with enjoyment, pleasure, intensity, post-ejaculatory prolactin, cabergoline, protirelin, arousal, anorgasmia, refractory period, opioids, naloxone, naltrexone, PET, carfentanil, receptor occupancy, μ, δ and κ. We looked for disagreement across studies and negative results. This was a targeted review without a registered protocol, exhaustive screening or duplicate independent extraction of every record. No pooled efficacy estimate was planned.

Priority went to men reporting pleasure at orgasm. Separate categories were an orgasm rating that combined several sensations, reported intensity, arousal, counts, recovery, circulating hormones, receptor availability and animal behaviour. Mixed-sex findings are labelled. Women's results, other rewards and animal studies provide context only. We used the original full paper for the paired ASES and PET analyses and the published abstract and article preview for the count analysis. Other sources include abstracts where full text was unavailable. An unreported number in a consulted abstract is not evidence that it is absent from all versions.

The chapters and the [evidence table](evidence.csv) link each interpretation to its source. The [input table](inputs.csv) lists the numeric contrasts used in the code. The results below concern paired **observations** in the sample. Day effects, noise, order effects, uncontrolled influences and selection can all contribute to a sign. No bound here applies to the number of men causally helped in a population.

## 1. What a paired statistic forces

[Krüger et al.](https://doi.org/10.1677/joe.0.1790357), pp. 360–363, describe the scale, planned paired tests, the two sequences and Figure 3. The text lists the appetitive and consummatory t values together, in that order. We use the second value in each pair (3.383 and 3.498), taking the positive direction to mean higher combined ratings on cabergoline versus placebo. This reading relies on the figure and surrounding comparisons. If the comparator differs, these calculations would concern that contrast instead. The degrees of freedom and reported completion support the same ten paired observations for each episode. We use the usual paired t statistic with the sample standard deviation of differences. There is no requirement of normality for the sign bound.

Let d be the vector of paired changes, n the number of pairs, and t positive. Divide by the observed mean so that the new mean is 1. This keeps all signs and t unchanged. For this normalized vector,

    sum(d) = n
    sum(d²) = n + n(n − 1) / t²

Let k be the number of strictly positive changes. The sum of positive changes is at least n. Its square is at most k times the sum of all squares by Cauchy–Schwarz. Hence

    k ≥ ceiling[n t² / (t² + n − 1)].

This gives 6 for each episode. Matching two sets of at least six within ten people forces an overlap of at least 6 + 6 − 10 = 2. No independence assumption connects the two episodes. Varying either t by a whole unit in its last printed decimal does not change the corresponding integer bound.

**Constructive check.** To get exactly k positives with k smaller than n, give k rows the first value below and the rest the second.

    a = 1 + sqrt((n − 1)(n − k) / k) / t
    b = 1 − sqrt((n − 1)k / (n − k)) / t

The bound guarantees b ≤ 0. For all positive changes in these examples use one value 1 + (n − 1)/t and n − 1 copies of 1 − 1/t. To attain any overlap from two through six, shift a block of six positives against the other six. For larger overlaps use that number of positives in each column with identical membership. The [examples](paired.txt) reproduce both statistics. This argument uses arbitrary real differences, without forcing the unpublished questionnaire items, score granularity or the other summaries in the article.

**A different result for an average.** For any fixed positive weights, the sample standard deviation of a weighted sum is at most the same weighted sum of standard deviations by the triangle inequality. Each positive mean is at least the smaller t times its standard deviation divided by √n. Therefore the weighted sum has t at least as large as the smaller t, or is a positive constant. At least six observed two-episode averages must be higher even though only two men need score higher twice. Using six aligned positives attains six. Averaging and requiring an increase both times ask different questions.

**Component ambiguity.** Illustrate this on a hypothetical four-item average. Give all items baseline 50 on a 0–100 scale and set the overall change to D = 5d. Give pleasure a change P of +10 or −10. Let each other component change by (4D − P)/3. Their average is D in either case. The tests verify the range for both signs for every synthetic row. There is no claim about actual ASES weights, or that a separate pleasure item was reported. The illustration demonstrates why a composite alone cannot recover the direction of a particular feeling.

## 2. How much depends on the number of tests?

For inferential sensitivity only, we use two-sided Student t reference probabilities on n − 1 degrees of freedom. These require the usual distributional conditions for paired inference, which the summaries do not let us check. The code evaluates the ratio of the integrals of sin(x) raised to the power df − 1 from zero to atan(√df / |t|) and from zero to π/2. It uses the standard reduction by two powers and checks published quantiles. Values differ slightly from analyses using unrounded statistics.

| Comparison | Raw p from t | Bonferroni for 2 | For 6 | For 18 |
|---|---:|---:|---:|---:|
| First orgasm score, t(9) = 3.383 | .00809 | .01618 | .04853 | .14559 |
| Second orgasm score, t(9) = 3.498 | .00674 | .01349 | .04047 | .12141 |

The hypothetical families are two orgasm scores, six subscales in one contrast, or six subscales for three active conditions each compared with placebo. These are sensitivity analyses. We do not assign a prespecified primary family to the authors. Bonferroni controls familywise error without requiring independent tests, but can be conservative for correlated outcomes. The sign-count arithmetic is independent of any choice of family.

The [PET paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10394307/) reports 21 uncorrected regional comparisons. For the hippocampus the oriented contrast is baseline minus post-orgasm tracer binding, t(5) = 2.90. Applying the same sign bound gives at least four of six with lower binding. This refers to **the observed region selected for attention**. The two-sided p from the rounded t is .03379. Applied across the 21 regions, the conservative threshold is .05/21 ≈ .00238 and the adjusted p ≈ .710. We use the statistic, rather than multiplying the coarsely rounded published p of .03. The authors also describe no surviving corrected whole-volume result. An exact statement about within-sample signs and uncertainty about regional localization can both be true.

## 3. How many men could account for sixteen extra orgasms?

[Sathe et al.](https://pubmed.ncbi.nlm.nih.gov/11395188/) report 67 and 51 events in 20 men, with respective standard errors of 0.2 and 0.3 events. Use the totals for arithmetic. Their exact means 3.35 and 2.55 agree with the displayed means at one decimal under half-up rounding. We assume complete paired exposure, one nonnegative integer count per man per condition, conventional sample SEM and half-up rounding to one decimal. We also repeat the calculation requiring every count to be at least one, since first-orgasm ratings are reported. We do not know all individual counts.

For sum S and sum of squares Q,

    SEM² = (nQ − S²) / [n²(n − 1)].

Enumerate nondecreasing integer rows with the required sums and with SEM in [0.15, 0.25) or [0.25, 0.35) as appropriate. The program uses integer arithmetic on the squared interval. For a remaining sum, the flattest possible integer tail minimizes its sum of squares. Putting all excess in the last position maximizes it. We prune only where the interval cannot be reached.

For each pair of sorted rows, maximize the number of strict wins by processing the smallest treatment count first. If it can beat the smallest remaining placebo count, assign it that win. Any larger treatment count displaced from that win could take the first count's former partner with no loss. Otherwise sacrifice the largest placebo count since the current treatment count cannot win. For the minimum, match the smallest treatment count to the smallest remaining placebo count that can meet or exceed it. This preserves larger comparators for later, and if none qualifies every remaining comparison must be a win. The tests independently enumerate all permutations for small examples.

| Minimum per session | Feasible treatment rows | Feasible placebo rows | Minimum and maximum men with more events |
|---|---:|---:|---:|
| 0 | 130 | 983 | 3 and 19 |
| 1 | 118 | 372 | 5 and 19 |

These extrema condition only on the stated summaries. With zero allowed, the three-person extreme alone does not reproduce a significant conventional paired t test. The abstract reports significance, so we also examine what happens **if** a two-sided paired t test at .05 is required. A positive statistic above 2.093 on 19 degrees of freedom forces at least four positive differences. Four increases of four and sixteen ties attain it with the required marginal SEMs (p ≈ .042). With at least one event per session, **both** the five-person and nineteen-person examples already pass that extra filter (p ≈ .022 and .046). These tests are of synthetic examples. The actual analysis, exact statistics, scale responses or raw data could narrow the bounds. [Explicit witnesses](counts.txt)

**Why counts matter.** The average difference of 0.8 is well defined from the totals. It alone cannot establish whether most participants repeated more often. Even knowing every count would leave the pleasure of each event unmeasured.

## 4. Reproduce

Run from this folder with Python 3.9 or newer. No network requests or third-party packages are needed.

```sh
python3 -B paired.py
python3 -B counts.py
python3 -B test_peak.py
python3 -B -m unittest
python3 -B export.py --check
```

The tests compare printed results to the checked-in transcripts, test the small-case enumerations, verify every displayed overlap and check the synthetic dataset. Running `python3 -B export.py` without the flag regenerates `examples.js`. Open `index.html` locally for the display. Citation checks and interpretation of the published scales require the original papers.
