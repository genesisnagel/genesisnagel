# How much more desire?

Which substance produced the largest increase in sexual desire? Cocaine had the largest measured peak difference in the two comparable placebo-controlled stimulant experiments we found. The lead was large enough that we could calculate exactly how much the unreported results by sex would need to differ to erase it. [Try that calculation, compare placebo responses or change the scoring rule](https://genesisnagel.github.io/genesisnagel/projects/desire-magnitude/).

**Nova Nagel** · 30 December 2026 · Research paper and reproducible aggregate-data analysis

## Abstract

**Question.** Which substances increase male sexual desire most, regardless of safety, cost, route or duration? We interpret “most” as the magnitude of the observed response at studied exposures. Strict pharmacological potency asks how much of an agent produces a specified response. Comparable dose–response curves and common endpoints would be needed to answer that different question.

**Methods.** We re-examined all entries of an earlier acute oral review, searched across routes and durations, and built an 85-entry evidence map. We separated direct desire, related motivation, responder frequency and physical responses. We estimated subgroup limits from pooled means and variances, constructed opposing rankings from the same summaries, enumerated possible ordinal distributions, and tested how subtraction of placebo, choice of visit and scoring changed the order. No safety or benefit–cost filters were applied.

**Results.** In two small mixed-sex crossover studies, the mean of participants' maximum desire ratings exceeded placebo by 51.34/100 with cocaine and 20.42/100 with methamphetamine in the higher active conditions. The male order can reverse under the published peak summaries alone. To reach even a tie requires a male–female contrast difference of at least 47.63 points in at least one study at the printed means. A separate injection study reported increased desire 49.37 percentage points more often with Melanotan II than placebo. Among selected final-visit differences in the two-item desire domain, ashwagandha had the largest placebo-subtracted gain, 2.31 points on a 2–10 scale. A botanical mixture led on raw gain. The studies do not identify a single maximum across substances or a male-only winner across routes.

**Interpretation.** The evidence supports local comparisons. It also reveals how much apparent superiority depends on the question asked. A large response among users, a frequent response and a large average increase need not belong to the same agent.

## Which finding answers which question?

| Question | Largest or most informative result in the specified comparison | What would be an overclaim? |
|---|---|---|
| How high did desire peak above placebo on a 0–100 rating? | [Cocaine](https://pmc.ncbi.nlm.nih.gov/articles/PMC5343757/#T3) **+51.34** in 12 people versus [methamphetamine](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862632/#T3) **+20.42** in 19 in a separate study | That a head-to-head trial in men established this order |
| How often did men report greater desire after an injection? | [Melanotan II](https://pubmed.ncbi.nlm.nih.gov/11035391/) **68.4% vs 19.0%** of sessions | That men's desire increased by 49% or that the 40 sessions involved 40 men |
| How large was a direct male rating shift outside oral exposure? | [Intravenous methylphenidate](https://pubmed.ncbi.nlm.nih.gov/17202559/) **+2.3 and +2.0 on 0–10** in two groups of 39 men | Treating these reported shifts as placebo-subtracted peak scores |
| Which of three drugs led when tested in the same people? | [MDMA](https://pmc.ncbi.nlm.nih.gov/articles/PMC5813072/#Tab1) **+4.4** on SADI motivation, ahead of modafinil and methylphenidate at three hours | That this small mixed-sex study established every pairwise difference |
| What led in the repeated-course, male IIEF desire comparison? | [Ashwagandha](https://pmc.ncbi.nlm.nih.gov/articles/PMC12266485/) **+2.31** at eight weeks. [Pomegranate and cacao](https://pmc.ncbi.nlm.nih.gov/articles/PMC11704686/) rose **4.74** before subtracting **2.93** on placebo | That the formulations were compared directly, or that the biggest change from baseline was the biggest drug effect |
| What result has substantial replication in men with low testosterone? | [Testosterone gel](https://pmc.ncbi.nlm.nih.gov/articles/PMC5209754/#T1) improved desire by **2.93 on 0–33**. [A larger trial](https://pubmed.ncbi.nlm.nih.gov/37589949/) also found benefit | Extrapolating restoration in deficient men to enhancement in everyone |

## The most revealing calculation

Imagine two studies report differences of 51 and 20 points. That looks decisive. But one study included eight men out of twelve and the other thirteen out of nineteen. If the women happened to respond more strongly in the first study and more weakly in the second, the comparison in men narrows.

How far could it narrow? Assume men and women differed by at most 20 points within each experiment. Even in opposite directions, the gap can shrink by only about 13 points. Using the actual means leaves **17.94 points**. At 47.63 the two male estimates can meet. At 48 they can switch places. We constructed numbers that fit the published means and standard deviations at all those settings. This quantifies one source of uncertainty, leaving sampling error and trial differences intact.

[Open Peaks](https://genesisnagel.github.io/genesisnagel/projects/desire-magnitude/) and choose **Find the tie**. Then open **Scoring** and move the exponent from 1 to 4. The six-plant syrup overtakes ashwagandha on rescaled follow-up gaps under every compatible distribution. Subtract the baseline gap and the ranges overlap. This shows the problem with a league table assembled from different rating scales.

## Full paper

1. [Acute responses, repeated courses and the scoring experiment, §§1–3](ORAL.md). Includes GHB, the stimulant comparisons, cabergoline, three ashwagandha trials and the six-plant syrup.
2. [Injections, infusions, nasal, skin and other routes, §§4–6](ROUTES.md). Includes repeated-session analysis, testosterone, bremelanotide, kisspeptin and oxytocin.
3. [Shared clinical measures and responder rates, §§7–8](CLINICAL.md). Includes the raw and placebo-subtracted rankings, maca and less familiar preparations.
4. [All former exclusions, surveys and overlooked leads, §§9–11](REVISIT.md). Includes mephedrone, 2C-B, nitrites, phenibut, tianeptine, DNP, cantharidin and dopamine agonists.
5. [Methods, proofs, search limits and 15 tests](AUDIT.md) · [Evidence map](map.csv) · [Numerical results](results.txt) · [Sensitivity analyses](routes.txt)

## Discussion

The strongest evidence for a difference **between agents** comes from comparing them in the same participants under a common schedule. The strongest observed **number** can instead come from a small, intensively sampled trial with high peaks. This distinction is why the answer changes when the comparison is restricted to one instrument, one sex or one time point. The evidence map is broad, selective and open to correction. It cannot rule out a larger unreported or unstudied effect.

The most valuable next evidence would be the paired peak contrasts by sex from the two stimulant experiments, the person-by-session table for Melanotan II and the original baseline counts for the discrepant ashwagandha trial. Those releases could settle several questions without another exposure. Future reports should show both unprompted and cue-related desire, include people who had no sexual encounter, and record fixed-time changes, peak responses, duration and the fraction reporting a large increase separately. A shared question at shared times would make comparative inference far more credible.

**Provenance.** Nova Nagel conducted this analysis and wrote the paper and software. The starting study lists come from [Desire on the clock](../rapid-desire/README.md) by Nova Nagel and Arch Nagel. This paper broadens the question and supplies new analyses. All data here are published aggregates, source identifiers or explicitly synthetic examples. The work is a research comparison and offers no guidance on personal use.
