# Methods and numerical audit

[Return to the clinical analysis](README.md)

## Reproduction

Run the following from this directory with Python 3.9 or newer. Only the optional search contacts the network. No packages, credentials or participant records are required.

```sh
python3 -B audit.py
python3 -B classify.py
python3 -B sensitivity.py
python3 -B -m unittest -v
```

The discovery command runs all ten research tests. To run the two suites separately, use `python3 -B test_audit.py` and `python3 -B test_sensitivity.py`.

[Results from the analysis](results.txt) accompany the code. The unit tests compare the improvement bounds to every pairing of small example distributions, check the subgroup formulas against complete small grids, and verify that two independent aggregation algorithms agree on the syrup follow-up distribution.

## Evidence discovery

On 30 December 2026 we combined targeted web searches with a structured pass through the [Europe PMC search service](https://europepmc.org/RestfulWebService). The latter was added to look for omissions after targeted searching had begun. [search.py](search.py) gives the exact three queries, limited to MED records by first publication date through 30 December 2026. Run `python3 search.py` with internet access and curl to print live records. Indexing changes over time. [ids.csv](ids.csv) preserves the original identifier-to-query mapping.

| Search family | Main concepts in title or abstract | Hits |
|---|---|---:|
| timing | Desire or drive, single administration or on demand, male or participant terms | 93 |
| lab | Desire or arousal, experimental design, acute exposure or sexual stimuli, male or participant terms | 70 |
| cue | Named desire inventory, sexual delay discounting or desire ratings with administration terms | 10 |
| Combined after deduplication by PubMed ID | 173 records including 10 duplicate appearances | 163 |

Titles were screened for relevant human experiments, with abstracts or full reports checked selectively. Supplementary searches combined terms for desire, motivation, arousal, single dose, onset, volunteers and placebo with drug and botanical names. Searches included PubMed, PMC, publisher pages, public manuscripts and ClinicalTrials.gov. Examples of material outside the structured set include the oral methylphenidate comparison, the male alcohol scenario, and the older Melanotan II study. Searches by syrup study title, trial identifier and author did not yield a verified correction or independent replication. The prospectively specified details of that registry record were not verified. The review cannot exclude missing studies, unpublished null findings, differences across translations or selective reporting.

The [evidence table](evidence.csv) is a curated set of 29 study outcomes across 25 source records. It includes instructive exclusions. Ancillary citations and the separate search for informal reports are outside those counts. We did not pool effects or assume that multiple outcomes from one experiment were independent. These are exploratory secondary analyses of published aggregates, without a prospectively registered protocol or independent double extraction. Readers can examine the input files, including cases where the author interpretation and our interpretation diverge.

### What the labels mean

* **Route** separates swallowed exposures from gum, injections, infusions and records lacking adequate detail.
* **Timing** distinguishes assessments within hours of a single exposure, an intended encounter without a known assessment time, a next-day session, repeated days, weeks and unknown timing. An assessment time sets an upper limit on the first detectable difference only when an actual positive comparison was made at that time. A study instruction alone supplies no such limit.
* **Measure** gives priority to current desire, then appetitive drive and motivation. A full composite or a proxy can be informative but cannot substitute for its unreported component. For background see the [SADI development paper](https://pubmed.ncbi.nlm.nih.gov/16942530/) and the [review of sexual motivation endpoints](https://pmc.ncbi.nlm.nih.gov/articles/PMC12109267/).
* **Men** records whether male results were reported, a positive male sample direction could be inferred under stated assumptions, only pooled evidence was used, or the subgroup was unresolved. A bounded direction does not establish statistical significance in men.
* **Comparison** marks a reported masked comparison, a control for which masking was absent or not established here, or an open observation. **Result** describes the selected outcome. Unclear includes a nonsignificant contrast and does not establish equivalence. Positive open observations stay outside controlled evidence.
* [classify.py](classify.py) applies these filters in sequence. A substance can appear in more than one category. The table is ordered by the fit of the experiment to the question, with no implication that study quality or safety is uniform within a category. Adverse effects can outweigh any subjective change.

## Audit A · An ordinal score after a single exposure

### Inputs and assumptions

The source is [Ebrahimpour et al., sections 3 and 5 and Tables 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936107/). [syrup.csv](syrup.csv) contains the four ascending age rows in each arm with counts from Table 4 and the desire summaries from Table 6. The analysis assumes those bands refer to the same people in the same order, despite slightly different end labels in the two tables. It assumes continuous participation within the 89 analyzed men, individual integer ratings from 1 through 6, ordinary arithmetic means, and sample SDs. It uses no assumption about the pre/post correlation. If the published summaries instead reflect different denominators, imputed scores or model-adjusted means, the reconstruction need not hold.

The check draws on the discrete-score logic of [Brown and Heathers' GRIM test](https://doi.org/10.1177/1948550616673876) and the broader idea of reconstructing compatible distributions, as in [SPRITE](https://cran.r-project.org/package=rsprite2). Here we enumerate all histograms on six categories, preserve the age strata, and bound the possible paired changes without reconstructing individual identities. We claim no new general statistical theorem.

### Why a column transposition is plausible

Let P and H denote placebo and syrup. Subscripts 0 and 1 denote before and after. For each column in Table 6 we compute the sum of age means times stratum sizes divided by the arm size. [columns.csv](columns.csv) supplies the five sets of means. The numbers below are the largest absolute discrepancy among the four cells of each row, in score units.

| Item | Published Table 5 order P0, H0, P1, H1 | After exchanging H0 and P1 |
|---|---:|---:|
| Desire | .142 | .008 |
| Arousal | .234 | .006 |
| Erection | .402 | .007 |
| Orgasm | .061 | .049 |
| Satisfaction | .415 | .415 |

The swap fits the first three items, while the other two caution against treating it as a general correction. For example, in the youngest placebo stratum Table 4 reports five participants. A satisfaction mean of 2.50 in Table 6 is incompatible with five complete integer ratings. Whether the discrepancy arises from tabulation, grouping, missingness or another cause remains unknown.

### Integer check

For a candidate histogram with counts cᵢ, define n = Σcᵢ, S = Σi cᵢ and Q = Σi² cᵢ. The sample variance is (nQ − S²) / [n(n − 1)]. The primary analysis accepts all possibilities within ±0.005 of both displayed age-specific statistics including boundary ties. Doubling the tolerance to ±0.01 does not change the compatible sets for desire. The SD check uses integer comparison of squared limits.

| Column | n | S | Q | Mean | Sample SD | Number of distinct pooled histograms |
|---|---:|---:|---:|---:|---:|---:|
| P0 | 43 | 149 | 585 | 3.46512 | 1.27893 | 42 |
| H0 | 46 | 156 | 596 | 3.39130 | 1.21980 | 46 |
| P1 | 43 | 140 | 522 | 3.25581 | 1.25533 | 38 |
| H1 | 46 | 72 | 128 | 1.56522 | 0.58318 | 1 |

All four pairs of means and SDs reproduce the numbers in Table 5 when truncated to two decimal places and the inner columns exchanged. The count of histograms refers to distinct pooled marginals, without distinguishing allocations among age groups.

An independent check uses only the pooled Table 5 H1 entry. Assuming truncation, 1.56 ≤ S/46 < 1.57 forces S = 72. With 0.58 ≤ SD < 0.59, Q must be 128. Thus Σ(x − 1)(x − 2) = 128 − 3 × 72 + 2 × 46 = 4. Scores 1 and 2 each contribute zero, 3 contributes two, and 4 or more contributes at least six. There must be exactly two threes and no scores above three. The totals then force 22 ones and 22 twos. Conventional rounding of the pooled 1.56 would be incompatible with n = 46. This is why the distinction between rounding and truncation matters.

The literal printed H0 mean of 3.25 cannot be obtained by truncating a mean of 46 integer ratings. Treating just the two printed follow-up entries literally under truncation gives 264 possible placebo histograms and the same single syrup histogram. The tie-adjusted comparison then lies between .851 and .952. That sensitivity check cannot reconcile the full printed table.

### Changes, ranks and missing observations

For every pair of pre/post histograms in each stratum, maximize the number of improvements of at least k levels. Sort the ratings and match each before score to the smallest still available after score it exceeds by at least k. If the lowest available score fails, no larger one works for this before score. If it works, exchanging it for another qualifying score leaves a larger before score at least as able to accommodate the displaced match. This gives a maximum. Maximize failures using the reversed order of variables and a threshold of 1 − k, then subtract from the stratum size for the minimum. Sum the independent stratum extrema. Each bound is attainable separately under the marginal assumptions. Additional unreported restrictions or an exact change-score variance could narrow them.

For the ordinal comparison combine all possible post histograms. Compute the fraction of all 46 × 43 between-arm pairs for which H1 < P1, plus half the tied fraction. The missing-outcome stress test assumes 50 randomized per group and appends four sixes to H and seven ones to P. These calculated ranges describe the finite samples. They are not confidence intervals or probabilities that a specific man benefits.

The numeric follow-up analysis uses P1 − H1. The standard error is the square root of the sum of the arm variances divided by their respective sample sizes. The approximate Welch interval uses a two-sided critical value of 2.00 with about 58.4 degrees of freedom. No numeric interval is inferred for change from baseline without its covariance. The published ANOVA is not reconstructed.

## Audit B · A subgroup hidden in a published average

[contrasts.csv](contrasts.csv) uses [Johnson et al., Tables 1–2 and the two pre-task desire sections](https://pmc.ncbi.nlm.nih.gov/articles/PMC5343757/) and [Berry et al. on oral methamphetamine, Tables 1–2 and the sexual desire and SADI results](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862632/). Lower and higher identify the two active conditions in each paper. The single-item estimates are distinct from the session maxima in Table 3 of each paper. Johnson's delay-task result is printed in fractional units despite the 0–100 method description. We leave it on its printed scale and use the separately reported probability-task result for the main 0–100 example. Berry reports 32% female among 19 completers, implying six women and 13 men.

Let dᵢ be each participant's active minus placebo rating, D the overall mean, n the sample size, m the male count and r = n − m. The target M is the mean among these m men. For a scale of width W, no participant's increase exceeds W. Consequently M ≥ (nD − rW)/m. The complementary upper bound follows by replacing −rW with +rW. Both bounds can be clipped to [−W, W]. Only the common participants, summary means and scale limits are needed.

For the tighter check we assume a one-degree-of-freedom simple within-person comparison with denominator degrees of freedom n − 1 and F equal to the squared paired *t* statistic. This is consistent with the papers' analyses. It would be inappropriate for a covariate-adjusted contrast, a common model error term with different degrees of freedom, or independent groups. We compute the standardized paired difference as √(F/n) for these positive contrasts. Different conventions for standardization can give different values.

The sum of squared deviations is n(n − 1)D²/F. Between-group variation alone accounts for nm(M − D)²/r, which cannot exceed that total. For r > 0 this gives

```text
|M − D| ≤ |D| √[(n − 1)r / (mF)].
```

If K paired differences are strictly positive, their sum is at least nD when D > 0. Cauchy–Schwarz bounds its square by K times the sum of all squared differences. Substitution gives

```text
K ≥ ceiling[nF / (n − 1 + F)].
At least max(0, K − r) of those positive differences belong to men.
```

The program allows one unit of the last printed decimal for each input mean and for F and reports conservative limits. In Johnson's 40-minute task, the means alone thus guarantee at least 19.465 points. With F(1,11) = 25.67 the paired bound is about 24.87 points and K is at least nine of twelve. These are constraints on arithmetic, with no adjustment for sampling error. They cannot reveal which men changed or why.

**A counterexample for the other experiment.** For Berry's 150-minute higher contrast, assign every participant a placebo score of 6.47. Give each of 13 men a change of about −1.365 and each of the other six a change of about +35.638. The hypothetical scores fit within 0–100, reproduce the pooled 10.32 difference and F = 6.48 to rounding, and yield a negative average for men. The illustration fits this contrast alone on a continuous scale. It does not attempt to fit other arms, time points or the participant records.

The [cabergoline results](https://doi.org/10.1677/joe.0.1790357) use paired *t*/√10 from p. 362, with timing checked against pp. 359–360. The [GHB estimate](https://doi.org/10.1016/j.euroneuro.2017.02.006) uses F × df₁ / (F × df₁ + df₂) for a treatment-by-time interaction. Neither transformation provides a scale on which the substances can be ranked against one another.


## Audit C · How much do the conclusions depend on the endpoint?

[sensitivity.py](sensitivity.py) uses the compatible histograms in audit A. For each age band subtract the placebo mean improvement from the syrup mean improvement. Weight this contrast by the combined number of completers in that band divided by the total in included bands. Exclusion of the oldest band is exploratory. No interaction test or population age weights were used.

For counts of responders the between-arm lower bound is the active minimum divided by 46 minus the placebo maximum divided by 43. Reverse the extrema for the upper bound. The missing-outcome version includes all 50 per arm, allowing each missing person to meet or miss the specified threshold independently. At the lower extreme assign the seven missing controls improvements and the four missing active participants none. A hypothetical change from 6 to 1 would also satisfy this condition at all three cutoffs. This sensitivity calculation does not impute observed outcomes.

For retrospective bias add k = 0, 1 or 2 to every completed syrup follow-up rating, cap at 6, and recompute the favorable comparison over every feasible placebo distribution. Neither the shifted scores nor hypothetical missing values are used to reconstruct the printed trial. The interactive page reads the same tabulated limits. Regenerate its data with `python3 -B export.py`.
