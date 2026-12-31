# Desire on the clock

How soon after swallowing something do men actually want sex more? Change the definition of improvement and see how the same trial can support very different answers. A second experiment shows how much we can learn about men from a study that reports men and women together.

**Nova Nagel and Arch Nagel** · 30 December 2026

Targeted evidence review and original analysis of aggregate data · Research manuscript, no peer review claimed

[Interactive analysis](https://genesisnagel.github.io/genesisnagel/projects/rapid-desire/) · [Candidate atlas and forum evidence](ATLAS.md) · [Methods](METHODS.md) · [Reproducible results](results.txt)

**Safety.** This is a study of evidence. It gives no regimen for self-experimentation. Some substances discussed can cause dependence, unconsciousness or death. Intoxication can remove the ability to consent. No measure of physiological response or desire establishes consent.

## Abstract

The most informative finding for a replication study comes from an Iranian herbal mixture. A single-dose trial asked men directly about desire. Its tables disagree, yet two readings of the data both yield a large difference between groups. What remains uncertain is **when** desire changed. The investigators collected the answer after intercourse. The experiments with the clearest timing face a different problem. Some measured response to an erotic cue, some studied intoxication, and some published only pooled results for men and women.

**No substance earns the title of strongest rapid oral enhancer of male desire.** No comparison here established a reproducible benefit within hours in men with persistently low desire, measured directly against competing treatments. The results below identify experiments worth explaining. A large laboratory response can come with impaired judgment, dependence or fatal toxicity.

## The answer changes with the question

| Question | Most informative evidence in this search | What remains unknown |
|---|---|---|
| Does a man report greater desire after one oral exposure in everyday life? | [Ebrahimpour et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936107/) found a large difference after a six-plant syrup. Our reconstruction puts the difference in improvement near 1.62 points on a six-category desire item. | The time of the first change, whether desire preceded sex, the active constituent and whether the effect replicates. |
| Was a desire-related change detectable in men within an hour? | In [Bosch et al.](https://pubmed.ncbi.nlm.nih.gov/28284776/), oral gamma-hydroxybutyrate (GHB) increased the motivation component of a sexual arousal inventory at the first follow-up, 50 minutes. | The comparison was exploratory. The inventory includes several sensations. GHB can cause unconsciousness and respiratory depression. |
| Did men report greater drive in a second encounter? | [Krüger et al.](https://pubmed.ncbi.nlm.nih.gov/14656205/) found increased appetitive scores during both sequences after cabergoline the preceding evening. | Ten men, two sequences in the same session. The experiment cannot establish same-hour onset or how much the refractory interval changed. |
| Does a large mixed-sample change require a positive average in the men? | Yes for one [oral cocaine experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC5343757/). Even extreme assumptions about the four women leave a positive mean contrast among the eight men. | This concerns an intoxicated, selected sample responding to a sexual scenario. It supplies no therapeutic justification. |
| Which common suggestion has unusually informative counterevidence? | In [Volkow et al.](https://doi.org/10.1176/ajp.2007.164.1.157), intravenous methylphenidate increased desire. The oral condition showed no detectable increase at 130 minutes. Another oral study found increased arousal to pictures. | Route, dose, sample and task changed. The experiments cannot assign the discrepancy to one of them. |

These are different outcomes. The units differ across comparisons. Selecting the largest number across rows would answer no coherent clinical question.

## What counted

The target was a change in **wanting sexual activity**, preferably reported before sexual cues or intercourse. The primary window was a single swallowed exposure followed by an assessment within six hours. We retained the next day and single-event studies separately, then looked at short courses and other routes to see which claims might have been misclassified. Six hours is a review convention. The broader question allows longer intervals short of weeks.

An erection measures genital response. Enjoying a picture measures pleasure. Choosing to extend it measures approach. Wanting sex with a particular partner is closer to the target, though still context dependent. Compulsive pursuit despite harm is an adverse outcome. A change in testosterone, brain activity or willingness to take risks cannot stand in for any of these.

The [methods and audit](METHODS.md) document a structured search of 163 unique indexed titles, supplementary searches, eligibility decisions, uncertainty, and executable analyses. This is a targeted review. It was neither preregistered nor exhaustive. The [study table](evidence.csv) separates results by route, timing, outcome and availability of male estimates. [The classification script](classify.py) shows which category each finding enters. No numerical confidence weights were fitted.

**Relation to prior work.** A [systematic review of peptides](https://pubmed.ncbi.nlm.nih.gov/43002584/) and a [structured narrative review of kisspeptin and melanocortins](https://pubmed.ncbi.nlm.nih.gov/43142949/) already distinguish sexual processing from durable clinical benefit. We consulted their indexed abstracts. We focus on swallowed exposures, identify the time and wording of the outcome, and ask which unreported response patterns are mathematically compatible with the published numbers. The [companion investigation](ATLAS.md) follows leads from older medicines, non-English research and informal reports to their strongest traceable endpoints.

## 1. An overlooked experiment with an unusually large result

[Ebrahimpour et al., Tables 1 and 4–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936107/) tested a mixture of tribulus, ginseng, ginger, carob, common poppy (*Papaver rhoeas*) and date palm material with honey. The authors describe the date palm component as pollen in the text and flower in Table 1. The intervention is the specific preparation. No comparison separated its constituents.

The researchers randomized 100 married, sexually active men in Iran. Known sexual dysfunction was an exclusion. Participants were instructed to take the assigned syrup 7–12 hours before intercourse. After at least one encounter they rated five aspects of sexual experience. The questionnaires provide no verified time of onset. The three weeks mentioned in the protocol were an allowance for participants to use the single dose. The abstract describes 100 men, but the analyzed groups were 46 and 43.

### What the tables tell us

On the Arizona Sexual Experience Scale (ASEX) desire item, lower scores indicate stronger desire. Here is what happens when the age-specific data are combined using the participant counts.

| Desire score | Placebo before | Syrup before | Placebo after | Syrup after |
|---|---:|---:|---:|---:|
| Published Table 5 | 3.46 | 3.25 | 3.39 | 1.56 |
| Reconstructed from Tables 4 and 6 | 3.465 | 3.391 | 3.256 | 1.565 |

The printed syrup baseline of **3.25 cannot come from 46 integer ratings** if the mean was truncated to two decimals. The ratings would have to add up to at least 149.50 and less than 149.96. There is no whole number in that interval.

The two inner values appear transposed. Their standard deviations follow the same pattern. Switching those columns also reconciles the arousal and erection means within 0.01, while substantial inconsistencies remain for other items. The original data and an author clarification would be needed to establish what happened.

The important consequence is arithmetic. Swapping the middle cells leaves the **difference in improvement** unchanged because the two middle values have the same sign in the calculation. Using the printed row gives (3.25 − 1.56) − (3.46 − 3.39) = **1.62**. Rebuilding it yields **1.617**. The estimated difference at follow-up alone changes from 1.83 to **1.69**, with an approximate 95% interval of 1.27 to 2.11 under a numeric-score model for completers. That interval omits reporting errors, missing outcomes and bias.

### How much could a few unusually enthusiastic men explain?

Under the stated scoring rules and the age-table assumptions, the only compatible follow-up distribution in the syrup arm is **22, 22, 2, 0, 0, 0** across scores 1 through 6. The first two categories contain 44 of 46 men. The same distribution follows independently from the pooled syrup follow-up mean and standard deviation if both were truncated at two decimals. It does not tell us which individual changed.

We enumerated every distribution compatible with each age group's reported mean and standard deviation. We then allowed every possible way to pair initial and final ratings within the same age group.

| Minimum change toward greater desire | Possible numbers improving on syrup, out of 46 | Possible numbers improving on placebo, out of 43 |
|---|---:|---:|
| At least one category | 33–46 | 5–30 |
| At least two categories | 18–37 | 0–15 |
| At least three categories | 6–20 | 0–8 |

These are mathematical limits on observed change, conditional on the reported summaries. Individual treatment effects cannot be recovered. The one-category ranges imply at least 71.7% versus at most 69.8% among completers. **The minimum gap in these percentages is only about two points.** The large average score difference is compatible with rather similar fractions improving at all. How far people moved matters. No clinical cutoff is assumed.

A second calculation treats the categories purely as ranks. Pick one completer from each arm at random. The syrup recipient has the more favorable follow-up rating in **87.9–89.6%** of these comparisons, counting ties as half. Under an extreme sensitivity check, assigning the worst score to all four missing syrup recipients and the best to all seven missing placebo recipients leaves **72.6–74.3%** and a mean gap of **1.02**. These hypothetical scores may be undefined in men who had no encounter. This exercise addresses the arithmetic of attrition alone.

### Three ways to challenge the result

1. **Age composition.** The difference in improvement favoring syrup was 0.93, 1.12, 1.56 and 2.92 categories, from youngest to oldest reported band. Giving both groups the age distribution of all 89 completers produces 1.66. Dropping the oldest band and reweighting the remaining 68 produces 1.27. Age composition alone cannot reverse the direction under this reconstruction. The oldest group also had more room to improve. A graded pattern in four small strata cannot establish that older men respond better.
2. **Who is missing?** At a threshold of one category the smallest possible gap in improvement rates is +1.97 percentage points among completers. If all seven missing placebo participants improved and none of the four missing syrup participants did, the lower limit becomes **−8 points**. The favorable average and the uncertain fraction improving can coexist even under the same assumptions about missing outcomes.
3. **When was the rating formed?** Suppose an enjoyable encounter made every syrup recipient report one category more desire than he would have reported beforehand, with no shift in placebo. Moving those ratings back one step reduces the favorable pairwise comparison from 88–90% to 64–68%. Two steps reduce it to 37–41%. These are deliberate stress tests. The data do not estimate the size, existence or direction of such a reporting effect.

This makes the order of assessments a central design decision. Even a complete follow-up of all 100 participants would leave the pre-encounter question unanswered if the only rating still came afterward.

### Why the trial still needs replication

The same experience can change the way a participant remembers both desire and satisfaction. Two placebo recipients were excluded because intercourse never occurred. The investigators described matching the packaging and appearance, but reported no test of whether participants could identify the syrup by taste. A commercial company supported the research. Five syrup recipients reported headaches. A small single-exposure trial provides little information about uncommon harm. No result here establishes the composition or safety of retail products.

**Ginger is a useful test of the temptation to single out one ingredient.** In [Wen et al.](https://pubmed.ncbi.nlm.nih.gov/36809190/), participants who had completed a neutral task reported greater arousal while viewing erotic material after ginger, including the men. In a [later experiment](https://pubmed.ncbi.nlm.nih.gov/43066473/) with 128 participants, a benefit on a sexual approach task appeared only in women. A separate 28-day study of 29 couples found no significant treatment effect. The studies assessed different behaviors. They offer a reason to examine cue sensitivity but no basis to credit ginger with the syrup result.

## 2. Two laboratory findings that depend on the clock

**GHB.** [Bosch et al.](https://doi.org/10.1016/j.euroneuro.2017.02.006) report 32 healthy men in the first experiment. The [article text, Experiment I](https://www.researchgate.net/publication/314718362_Neural_underpinnings_of_prosexual_effects_induced_by_gamma-hydroxybutyrate_in_healthy_male_humans) reports a treatment-by-time interaction on the motivational component of the Sexual Arousal and Desire Inventory (SADI), F(3,84) = 5.28, *p* < .01, corresponding to partial η² ≈ .159. This describes variation in the repeated-measures model. It does not mean 15.9% more desire. The degrees of freedom warrant caution about the exact effective sample.

The uncorrected follow-up comparisons detected motivational and evaluative effects at 50 minutes and a physiological effect at 100 minutes. A separate experiment found that even neutral images of people could elicit more arousal. A lower threshold for interpreting cues as sexual could raise an arousal score without a corresponding increase in desire during an ordinary day. Sedation also matters. [Sodium oxybate prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=926eb076-a4a8-45e4-91ef-411f0aa4f3ca) warns of profound central nervous system depression, including respiratory depression. Alcohol and sedative hypnotics are contraindicated. Intoxication can incapacitate a person. Arousal cannot establish consent.

**Cabergoline.** The word *acute* in [Krüger et al.](https://doi.org/10.1677/joe.0.1790357) conceals an important timing distinction. The men took the oral drug the evening before the test. The ten participants completed counterbalanced, single-blind sessions involving film, masturbation, a pause and renewed stimulation. They rated both phases after the session. Appetitive paired *t* values of 2.681 and 2.465 give within-person standardized contrasts of **0.85 and 0.78**. Both nominal tests met .05. These are correlated results in the same men among multiple scales. Better ratings of recovery do not establish a shorter refractory interval.

The contrast disappeared in a condition that also used a prolactin-releasing agent. That is suggestive, but the interventions affect other signaling pathways. A significant result in one condition and a nonsignificant result in another cannot establish a difference between them. A [later four-group study of 48 men](https://pubmed.ncbi.nlm.nih.gov/26786495/) reported improvement on several sexual measures with cabergoline. The accessible abstract does not resolve timing or provide a comparable desire contrast. [Cabergoline labeling](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=275a6a25-c3c9-4258-a610-0b00752517f7) warns about orthostatic hypotension, valve disease and harmful compulsive urges, including sexual urges.

## 3. What can a pooled result tell us about men?

Two controlled crossover studies asked participants to rate desire on a 0–100 scale. Each participant contributed both an active and a placebo observation. Published averages combined men and women. A simple calculation can sometimes tell us the direction of the male sample average without assuming the sexes responded alike.

In [Johnson et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5343757/), twelve people who met criteria for cocaine abuse or dependence included eight men. At the task scheduled 40 minutes after oral administration, the higher active condition averaged 59.75 versus 13.42 with placebo. The difference of 46.33 across twelve participants sums to about 556 points. The four women could contribute at most 400, even if every one went from zero to 100. **The male sample average must have risen by at least 19.4 points**, without using a *p* value. This is a property of this particular sample, with sexual scenarios and hypothetical decisions. It is neither a male population estimate nor a finding about men with low desire.

The paired test statistic puts a further limit on how unevenly the difference could be distributed. Under the assumptions detailed in [Methods](METHODS.md), at least **five of eight** men had a positive contrast. In the [oral methamphetamine study by Berry et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862632/), the same approach to the single desire item at 150 minutes cannot even determine the direction in the men. A significant pooled result does not settle a male-specific question.

| Endpoint, higher active condition | Pooled active minus placebo | Possible male mean difference, conservative outer limits | Minimum men with positive contrast |
|---|---:|---:|---:|
| Johnson, task scheduled at 40 min, 0–100 | +46.33 | +24.86 to +67.81 | 5 of 8 |
| Berry, oral methamphetamine, single desire item at 150 min, 0–100 | +10.32 | −1.38 to +22.06 | 0 of 13 |
| Berry, oral methamphetamine, full SADI following fantasy, inventory points | +35.21 | +6.35 to +64.11 | 2 of 13 |

The last two rows show how changing the question can change the conclusion **within a single experiment**. The fantasy task began five minutes after the direct rating. It combined desire with arousal and other sensations. The result cannot isolate the contribution of fantasy because instrument, timing and stimulus all changed. Neither the table nor its bounds compare the efficacy of the drugs. [The CDC describes serious risks from stimulants](https://www.cdc.gov/overdose-prevention/about/stimulant-overdose.html), including myocardial infarction, stroke, overheating and fatal overdose.

## 4. Findings that change when the outcome changes

| Candidate | What the human evidence adds |
|---|---|
| Methylphenidate, MDMA and modafinil | In a [four-condition crossover](https://pmc.ncbi.nlm.nih.gov/articles/PMC5813072/) with 24 participants, one missing SADI record, only MDMA separated from placebo on the exploratory motivation scale at three hours, 4.8 versus 0.4 in Table 1. In a [different crossover](https://pubmed.ncbi.nlm.nih.gov/25498417/) with 30 adults, methylphenidate increased arousal to explicit pictures and MDMA did not. The experiments used different exposures and questions. Neither gives a male-specific ranking. |
| Alcohol | [Gilmore et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4938155/) analyzed 118 men. Drinking affected positive mood, with no statistically significant effect on desire for the partner in a scenario. [A separate experiment](https://pubmed.ncbi.nlm.nih.gov/27129419/) found reduced willingness to wait for protected sex. More risk taking need not mean greater desire. |
| Theacrine | A [two-part study](https://pubmed.ncbi.nlm.nih.gov/27164220/) mentions improved libido in one subgroup of a seven-day, nine-person open study. The separate blinded single-dose experiment in 15 people reported significant interactions for energy, fatigue and concentration. Its abstract supplies no positive placebo contrast for libido. |
| Levodopa and alpha-2 antagonists | [Levodopa](https://pubmed.ncbi.nlm.nih.gov/15470373/) altered a reflex in men without increased subjective or genital arousal. An [experimental alpha-2 antagonist](https://pubmed.ncbi.nlm.nih.gov/7871090/) increased arousal before erotic stimuli but was infused and raised blood pressure and heart rate. A [yohimbine study](https://pubmed.ncbi.nlm.nih.gov/9015579/) found mixed activity and genital effects. [Yohimbe products](https://www.nccih.nih.gov/health/yohimbe) carry cardiovascular and seizure risks. |
| Naltrexone | [Three days in 20 men](https://pubmed.ncbi.nlm.nih.gov/11395188/) increased orgasm count and some intensity ratings. A [later experiment in 64 adults](https://pubmed.ncbi.nlm.nih.gov/36356514/) found reduced acute subjective arousal. Neither isolates immediate desire in men. |
| Melanotan II and kisspeptin | [Injected Melanotan II](https://pubmed.ncbi.nlm.nih.gov/11018622/) raised reported desire in a ten-man study. Four of 19 active injections caused severe nausea. [Intravenous kisspeptin](https://pubmed.ncbi.nlm.nih.gov/36735255/) in men with low desire affected brain responses, tumescence and happiness about sex. Neither experiment tested swallowing a compound. |
| On-demand erection treatments | For [sildenafil and related drugs](https://pmc.ncbi.nlm.nih.gov/articles/PMC4443003/), rapid erectile response is a different clinical endpoint. In an [on-demand arginine aspartate plus adenosine monophosphate study](https://pubmed.ncbi.nlm.nih.gov/23413135/) the desire domain was specifically among those without significant improvement over placebo. |
| Supplements and longer-term treatment | [Maca](https://pubmed.ncbi.nlm.nih.gov/12472620/) showed a desire signal at eight and twelve weeks. A [fertilized egg preparation](https://pubmed.ncbi.nlm.nih.gov/9100160/) was described as taking one to two weeks. A [four-ingredient drink](https://pmc.ncbi.nlm.nih.gov/articles/PMC8443991/) improved some scores over baseline after 14 days, but Tables 2–3 show no significant desire advantage over placebo. The [male flibanserin registry entry](https://clinicaltrials.gov/study/NCT04002661) specifies a three-month primary outcome. |

## 5. What about less familiar substances?

The [atlas](ATLAS.md) highlights two especially informative cases. **Ferutinin** changes the timing of sexual behavior in rats, with the apparent direction depending on the exposure schedule. **Butea superba** illustrates how changing a batch can change the apparent identity of an intervention. Neither provides a demonstrated rapid desire effect in men. A third lead, the sometimes cited use of **bupropion** as needed, illustrates why a response rate combining several symptoms and schedules cannot answer this question.

## 6. The experiment most likely to change the answer

First seek the original age counts, outcome coding, collection times, allocation records and an explanation of the apparent column exchange in the syrup trial. A chemically characterized, independently screened preparation and a credible taste and aroma match would be prerequisites for a meaningful replication. The [FDA's warnings about hidden ingredients](https://www.fda.gov/drugs/medication-health-fraud-notifications/sexual-enhancement-and-energy-product-notifications) concern the broader market. They supply no evidence that this trial preparation was adulterated.

A useful replication would recruit men with bothersome low desire as well as a separately analyzed comparison group. It would measure **desire before any erotic material**, including in men who never initiate sex. Predefine a primary time-averaged placebo difference over the first six hours and a secondary interval through the next day. Collect current desire at baseline, 30 minutes, one, two, four, six, twelve and 24 hours. Preserve missing observations and reasons. Record subjective intoxication, nausea, mood, perceived assignment, arousal, erection and adverse effects separately.

To distinguish spontaneous desire from enhanced response to cues, randomly assign participants to a neutral-only assessment schedule or to the same schedule with a standardized erotic cue introduced at a prespecified visit. The treatment difference before that cue tests spontaneous desire. The difference between groups in the treatment response to the cue tests amplification. A post-encounter rating is a third question. Keeping a neutral-only group prevents earlier erotic testing from contaminating later estimates of spontaneous desire.

If the mixture replicates, compare the characterized mixture with a matched version lacking ginger, ginger alone and placebo in a separately powered, blinded factorial study. That design can ask whether ginger contributes alone or changes the effect of the rest of the mixture. A botanical ingredient becomes a convincing lead only if the data distinguish its contribution. All proposed studies require appropriate ethical and safety review. No hazardous intoxication arm is necessary.

**What would change the conclusion?** Independent trials using the same desire measure, time window, population and comparator, with sex-specific estimates and uncertainty, could support a ranking. The priority now is to distinguish initiating desire from amplifying a response once sexual activity is already underway.


## Contributions and materials

Arch Nagel developed the outcome framework, investigated less familiar medicines, informal sources and international literature, and assembled the candidate screen. Nova Nagel reviewed controlled human experiments, checked the selected bibliographic records, developed the numerical audits and interactive analysis, and integrated the paper. Both contributed to the interpretation. The underlying studies remain the work of their authors. This review uses published summaries, with no access to individual records.

The [methods](METHODS.md) give the calculations and assumptions. The [clinical evidence table](evidence.csv), [candidate table](atlas.csv) and [search identifiers](ids.csv) serve separate purposes and overlap. Their sizes cannot be added to count studies.
