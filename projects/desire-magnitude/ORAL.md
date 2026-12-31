# How much did desire increase after an oral exposure?

[Main paper](README.md) · [Numerical audit](AUDIT.md) · [Previous exclusions](REVISIT.md)

## Three different front-runners

The clearest large **same-day peak** in our numerical set was the oral cocaine experiment. The largest active versus placebo difference in participants’ maximum ratings was 51.34 on a 100-point scale. That is a mixed-sex sample estimate. In the larger of the two contrasts the male sample difference must have been positive under the reported scoring assumptions. Its exact magnitude is unknown.

For a **repeated course in men**, ashwagandha stands out. Two trials reported remarkably similar eight-week differences on a multi-item desire inventory, yet the same two trials gave very different answers on desire over the preceding day. A third produced a very large standardized difference but a much smaller difference as a fraction of the possible score.

For a **single exposure in men followed by sex**, the Iranian herbal mixture remains a striking observation. It has no verified time to first effect. The size of its advantage over placebo depends strongly on how we value the highest levels of desire.

These are comparisons of reported responses at the studied exposures. Pharmacological potency in the strict sense would require comparable dose–response curves at a common effect level. A study of one exposure cannot identify a compound’s maximum possible effect.

## 1. Peak, present and prompted desire

One unusually close match comes from two placebo-controlled crossover studies using a 0–100 sexual desire rating. [Johnson et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5343757/#T3) studied 12 people, eight men. [Berry et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862632/#T3) studied 19 people, 13 men by the reported sex composition. Both samples had prior stimulant exposure. A and B follow the two active columns of each source table.

| Study and condition | Active mean peak | Placebo mean peak | Difference | Outer limits on the male sample difference |
|---|---:|---:|---:|---:|
| Johnson, cocaine A | 50.42 | 12.08 | +38.34 | +11.24 to +70.02 |
| Johnson, cocaine B | 63.42 | 12.08 | **+51.34** | +27.00 to +83.77 |
| Berry, methamphetamine A | 19.89 | 8.16 | +11.73 | −14.23 to +37.69 |
| Berry, methamphetamine B | 28.58 | 8.16 | **+20.42** | −10.46 to +51.30 |

Limits use sample means, SDs, counts and plausible support. They describe incomplete reporting rather than sampling uncertainty. Berry’s Table 3 footnote mentions a pre-drug reference, while its methods describe a maximum. Allowing changes as low as −100 gives the conservative limits shown. Treating peaks as raw 0–100 ratings gives −2.91 to +41.78 for Berry B. The sign is unresolved either way.

The mean of each participant’s peak rewards a transient spike. Two people can peak hours apart. A longer observation period or more frequent questions can increase the maximum even if the underlying average stays constant. The studies used different schedules, different surrounding tasks and different participants. This is descriptive comparison across experiments. Neither study randomized anyone between the two drugs.

### Could the order actually reverse for men?

Yes, given the peak summaries alone. The pooled gap for B differs by 30.92 points, so a reversal seems implausible at first. We constructed two sets of hypothetical continuous ratings between 0 and 100. **Both reproduce all four B and placebo means and SDs** as printed.

| Possible allocation | Cocaine, male difference | Methamphetamine, male difference | Larger |
|---|---:|---:|---|
| 1 | +48.00 | +20.84 | Cocaine |
| 2 | +29.00 | +30.84 | Methamphetamine |

In the second allocation the eight men average 46 and 17 on the Johnson active and placebo measures. The 13 men average 39 and 8.16 on the corresponding Berry measures. The other participants and the within-group scatter absorb the remainder. [The construction](witnesses.py) fits just these marginal moments. It imposes no unpublished sex-specific variance, time series, test statistics or extra constraints from other conditions. It proves that those moments are insufficient to rank men. It does not assign probabilities to the two allocations.

### How large would the sex difference need to be?

A reversal is possible, but it takes a lot. Let H be an upper bound, in points, on the **absolute difference between the male and female sample contrasts within each study**. Male response can differ from the overall contrast by at most the female fraction times H. The two sample fractions were 4/12 and 6/19. The most adverse possible gap for men is therefore bounded below by

    30.92 − (4/12 + 6/19) × H.

If each sex difference is at most 20 points, cocaine still leads in the male samples by at least **17.94** points. Even a 40-point cap leaves **4.96**. The lower bound first reaches zero at **H = 47.6335**. This threshold is sharp under the printed continuous moments. [Constructive examples](witnesses.py) give a tie at 35.46 in both male samples, then a reversal at H = 48 (35.34 vs 35.58). This is the minimum common ceiling that allows a tie with the two sex differences acting in opposite directions. It does not mean that both differences have to exceed the threshold.

The result is about **these samples with the printed means treated as exact**. We do not know the actual sex differences. Random error and differences between experiments remain even if H is zero. [Illustrative intervals](routes.txt) show how much uncertainty the small samples alone allow.

### Other measurements in the same experiments

A different question in the same studies produced different numbers. Johnson recorded 59.75 versus 13.42 before a probability task involving a hypothetical partner, a **46.33-point** contrast. Berry recorded 16.79 versus 6.47 at 150 minutes before deliberate fantasy, a **10.32-point** contrast. These results are correlated with the peak observations. Counting them as extra studies would give the same participants several votes.

### A direct comparison using a motivation subscale

[The four-condition experiment, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5813072/#Tab1) put MDMA, methylphenidate, modafinil and placebo into one randomized crossover in 24 healthy adults, half men, with one missing inventory. At three hours the Sexual Arousal and Desire Inventory (SADI) motivation means were 4.8, 1.1, 2.5 and 0.4 respectively. **MDMA had the largest observed contrast, +4.4**, followed by modafinil +2.1 and methylphenidate +0.7. Only MDMA separated statistically from placebo on that subscale. That finding alone cannot establish significant differences between active conditions. Of the motivation items, only anticipation showed a significant effect. A narrow change can move a broad index.

[Bosch et al.](https://pubmed.ncbi.nlm.nih.gov/28284776/) found a GHB effect in 32 men on several SADI components. The [full report, experiment I](https://www.researchgate.net/publication/314718362_Neural_underpinnings_of_prosexual_effects_induced_by_gamma-hydroxybutyrate_in_healthy_male_humans) gives a motivation interaction F(3,84) = 5.28, partial η² ≈ .159, with an exploratory difference at 50 minutes. A time interaction cannot be converted directly to points of desire or to a percentage increase. [Krüger et al.](https://doi.org/10.1677/joe.0.1790357) observed two increases in appetitive ratings after cabergoline the preceding evening in ten men. Paired standardized differences of 0.85 and 0.78 describe two sequences in those same men. Neither statistic measures duration.

## 2. A botanical with three very different effect sizes

[Ashwagandha study A, Mutha et al., Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12266485/) randomized 100 men and analyzed efficacy in 93. [Study B, Khanna et al., Table 2](https://www.frontiersin.org/journals/reproductive-health/articles/10.3389/frph.2026.1774098/full) studied 76 men. Both compared root extract with placebo over eight weeks. The trial registrations differ (CTRI/2022/09/045646 and CTRI/2022/11/047501). Product names or botanical species alone cannot guarantee comparable formulations. Neither result describes a single use.

| Desire outcome at eight weeks | Mutha | Khanna |
|---|---:|---:|
| Baseline Sexual Desire Inventory (SDI-2), active vs placebo | 57.77 vs 57.33 | 17.21 vs 17.24 |
| SDI-2 change, active vs placebo | +20.89 vs +6.26 | +10.66 vs −3.61 |
| Reported difference in change, 95% interval | **+14.63** (7.67 to 21.59) | **+14.26** (9.65 to 18.87) |
| Previous 24 hours, single item 0–3, difference in change | +0.32 (−0.04 to +0.69) | ≈+1.26 from reconstructed means |
| That item as a share of its possible span | 10.7% | 42.1% |

Contrasts use the authors’ printed estimates where available, so subtracting rounded inputs can differ by a hundredth. The two SDI-2 contrasts differ by only 0.37 points, while baseline scores differ by about 40 points. The placebo arm rose in one and fell in the other. We would check whether identical items and scoring conventions were used before pooling. The 24-hour item makes the studies look far less similar.

**A check on who was analyzed.** Mutha’s Table 2 gives a baseline mean of 1.62 in all 50 active participants and 1.09 in the 47 retained. Integer 0–3 ratings would require the three omitted men to contribute 30 points when they could supply at most nine. The corresponding placebo totals require 13 points from four omitted men, whose maximum is 12. Even allowing continuous scores rounded to two decimals cannot close either gap. The table cannot describe nested samples with the same baseline measure under those assumptions. We retain the published results and flag the need for clarification. The inconsistency does not establish its cause or imply that every outcome is wrong.

**A third ruler.** [Chauhan et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9297375/) randomized 50 men reporting low desire. On the stated 0–24 DISF-M desire domain, scores moved from 10.60 to 16.20 versus 10.32 to 12.64. The net gain was 3.28 (reoriented 95% interval 2.88 to 3.67), or **13.7% of the stated span**. The final 3.56-point separation divided by the root mean square of the two final SDs (1.00 and 1.18) is **3.26 SDs**. The impressions differ because the participants’ scores cluster tightly. That ratio uses final scores, not change-score SDs. Three discontinuations and commercial funding warrant checking the analyzed sample.

## 3. Can a different scoring rule change the winner?

We compared two trials in men with sufficient information for an unusually detailed audit. One measured desire over the preceding day at eight weeks. The other, [Ebrahimpour et al., Tables 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936107/), tested a mixture of tribulus, ginseng, ginger, carob, common poppy and date palm material with honey. Participants were instructed to use the syrup once 7–12 hours before sex and rated desire afterwards. The 89 completers, drawn from 100 randomized men, did not have diagnosed sexual dysfunction. Our [earlier paper](../rapid-desire/README.md) documented inconsistent summary columns. We rely on age-stratified desire summaries, not a presumed correction to the source.

For Khanna, the reported means and SDs predict exactly one possible set of 38 final ratings in the active group if the scores are integers and the SDs are sample SDs. There were **0 with no desire, 2 with mild, 22 with moderate and 14 with strong desire**. There are three possible control distributions. That lets us answer more precise questions without individual records.

| At week eight | Active | Placebo, compatible counts | Difference in proportions |
|---|---:|---:|---:|
| Any desire | 38/38 | 33–35/38 | +7.9 to +13.2 percentage points |
| At least moderate | 36/38 | 2–6/38 | +78.9 to +89.5 points |
| Strong | 14/38 | 0–2/38 | +31.6 to +36.8 points |

These are group differences in the fraction crossing a level at follow-up. They cannot tell us which individual improved. The largest separation occurs in the middle. The syrup’s advantage in the **highest category** was larger, +40.8 to +47.8 points. “Highest” has different wording in each study.

Assign the lowest response 0 and the highest 100. Let each intermediate response have value 100 times its fractional position raised to a common exponent. Varying this exponent preserves the order of responses. It changes what a step is worth. Using all matching distributions gives these **follow-up gaps** in rescaled points.

| Exponent | Ashwagandha, eight weeks | Syrup, one encounter | Larger observed gap |
|---:|---:|---:|---|
| 0.5 | 31.75–33.24 | 22.13–24.36 | Ashwagandha |
| 1 | 42.98 | 33.81 | Ashwagandha |
| 2 | 48.25 | 43.72 | Ashwagandha |
| 4 | 42.01–44.35 | 47.33–49.47 | Syrup |

This reversal holds for **every** histogram consistent with the stated inputs. Baseline subtraction broadens the ranges, and at exponent four the change contrasts overlap slightly. When equal spacing is used the net increases are 42.11 and 32.34 points of span. The exercise tests how ranking depends on scoring, even before asking whether these populations and time horizons are exchangeable. It does not establish comparative efficacy. Two decimals identify the calculations, not clinical precision.
