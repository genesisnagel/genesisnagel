# After the peak

Change which men give a higher score twice without changing either published test. Then vary the number of brain regions tested and the distribution of orgasm counts. See how much each result can tell us about pleasure.

**Prolactin, opioid receptors and the pleasure of male orgasm**

Nova Nagel and Arch Nagel · Evidence review and secondary analysis

[Interactive examples](https://genesisnagel.github.io/genesisnagel/projects/after-the-peak/) · [Prolactin and dopamine](PROLACTIN.md) · [Opioid receptors](OPIOIDS.md) · [Proofs and code](METHODS.md)

## Abstract

An orgasm can feel intense without being particularly pleasant. A man can also find a second orgasm easier to reach while enjoying the first one less. These distinctions change how we interpret the evidence for two proposed regulators of male sexual pleasure.

Circulating prolactin often rises after orgasm. An acute dopamine agonist experiment improved a combined orgasm rating, but it did not isolate either pleasure or the effect of prolactin. Opioid blockade reduced reported pleasure in a small experiment, whereas a different antagonist study found greater intensity and more orgasms. Brain imaging gives a preliminary lead for μ-opioid signalling. The available human results do not identify a receptor subtype as necessary for pleasure or establish that a lower prolactin level makes an orgasm more pleasant.

We derive bounds on the number of men whose ratings or counts could have increased. We also examine how the interpretation of the imaging finding changes when all regions tested are considered. **The strongest evidence concerns an event that occurred, how it was rated as a whole, or whether it occurred again. The pleasantness of the peak remains the least well quantified of those outcomes.**

## Try it

Start with the [two rows of ten men](https://genesisnagel.github.io/genesisnagel/projects/after-the-peak/). Move the slider from two to ten. Each column represents one synthetic participant. Both published t statistics stay fixed. Then reverse the pleasure component in a hypothetical score. Even an increase in the combined rating for every person can hide a decrease in pleasure.

## 1. What would count as evidence?

Our target is the change in **how good the orgasm itself feels** in adult men. A direct participant rating is the appropriate outcome for a subjective sensation. The anatomical or biochemical precision of a measure cannot compensate for asking a different question.

| Question | Closest observation | Remaining gap |
|---|---|---|
| Is pleasure altered by opioid blockade? | [Eight men in a naloxone crossover](https://pubmed.ncbi.nlm.nih.gov/2401707/) reported less arousal and pleasure at orgasm. | The abstract gives no separate pleasure effect size. The measured hormone change concerns oxytocin. |
| Do men with lower prolactin report more enjoyment? | [European Male Ageing Study](https://pubmed.ncbi.nlm.nih.gov/24345293/), 2,948 men with measurements. Lower levels were associated with less enjoyment relative to a year earlier. | A comparison between men cannot predict the effect of changing a hormone in one man. |
| Can changing prolactin and dopamine alter orgasm ratings? | [Ten-man crossover](https://doi.org/10.1677/joe.0.1790357). Higher combined scores with cabergoline in both episodes. | Quality, intensity, duration and release contributed to the score. The hormone and drug effects are entangled. |
| Does a μ-opioid signal accompany orgasm? | [Six-man PET experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC10394307/). Lower hippocampal tracer binding after orgasm. | A 51-minute scan and a single nominal finding among 21 regions cannot isolate the peak. |
| Can ratings of intensity and frequency rise during an antagonist experiment? | [Twenty-man naltrexone crossover](https://pubmed.ncbi.nlm.nih.gov/11395188/). First-orgasm intensity averaged 3.7 versus 3.0. Two-hour totals were 67 versus 51. | Pleasantness was not reported separately. Counts also depend on motivation, time and recovery. |

## 2. How the two mechanisms intersect

One human experiment connects the two parts of this question. In a [study of 64 adults](https://pubmed.ncbi.nlm.nih.gov/36356514/), naltrexone raised prolactin levels, reduced the additional rise around orgasm and lowered reported arousal. A higher starting level and smaller later increment can coexist. The study compared sexual and control sessions within participants, while the drug assignment differed between participants. Its aggregate outcome does not establish a male pleasure effect.

The [reported group means around orgasm](https://www.sciencedirect.com/science/article/abs/pii/S0306453022003092) illustrate how the two hormonal effects fit together. All values are prolactin in µg/L. The final column subtracts the first measurement from the second.

| Group | Before orgasm | After orgasm | Rise |
|---|---:|---:|---:|
| Placebo | 8.1 | 17.3 | +9.2 |
| Naltrexone | 15.5 | 18.5 | +3.0 |

If we looked only at the last blood draw, we would see a difference of just 1.2. The groups had started 7.4 apart. The rise was therefore **6.2 µg/L smaller** with naltrexone. These are descriptive differences between rounded group means in a mixed-sex study. The study enrolled 64 participants, but the reported hormone test has 37 denominator degrees of freedom. We do not assume 64 complete hormone records or infer a male-specific effect.

Consider three possible explanations.

1. **An earlier hormonal influence.** An intervention changes prolactin before stimulation. This affects arousal or the later experience. One would need an intervention separating the hormone from the drug's other actions.
2. **A common cause.** A drug or neural process changes both the experience and pituitary output. The two measurements can track one another even if the hormone does not mediate the experience.
3. **Feedback after the event.** The response to one orgasm influences readiness for another. This could explain a change in repeat counts but cannot, by itself, explain a change in first-orgasm intensity.

The measured sequence excludes some time orderings. A rise observed only after orgasm cannot account for earlier arousal through that later rise. Earlier prolactin and central opioid signalling remain possible influences. None of the experiments apportions pleasure between the two systems.

## 3. Three quantitative results

**Repeated scores.** Taking the two paired statistics in the cabergoline study as the reported active-versus-placebo contrasts, each requires at least six of ten men to have given a higher combined rating. Between two and ten could have done so **both times**. Every overlap is achievable from the paired statistics alone. At least six must have a higher two-episode average. A group result that recurs is different from an individual result that recurs. [Paired analysis](METHODS.md#1-what-a-paired-statistic-forces)

**Receptor imaging.** At least four of six men must have had lower hippocampal binding under the reported paired contrast. The p value reconstructed from t(5) = 2.90 is about .034. Protecting all 21 regional tests with Bonferroni yields about .71. Evidence for a within-sample pattern can be much clearer than the evidence for singling out that region in the population. [Multiplicity analysis](METHODS.md#2-how-much-depends-on-the-number-of-tests)

**Repeat orgasms.** Exact enumeration of the published totals and rounded standard errors permits examples in which five men or nineteen men had higher counts, assuming everyone had at least one orgasm in each session. Both examples even pass a conventional two-sided paired t test at .05. Relaxing the minimum changes the lower bound. These examples are mathematical possibilities, not estimates of who benefited. [Count analysis](METHODS.md#3-how-many-men-could-account-for-sixteen-extra-orgasms)

## 4. A more informative human comparison

The clearest next measurement would be a separate, prospectively specified first-orgasm **pleasantness** rating. Record intensity and duration independently, arousal before orgasm, satisfaction after it and the opportunity and willingness to repeat. Report how often orgasm occurred under each condition. A treatment could change who reaches orgasm. Comparing only completed orgasms can then compare different people. Coding an absent orgasm as a zero pleasure score answers another question.

A useful report would give both the paired changes among men who reached orgasm in both conditions and the full table of who reached it in neither, one or both. It would state how involuntary missingness, dropouts, period and order effects were handled. Repeat-event analyses require the same accounting. Publish paired variability and joint signs alongside means. That small addition would eliminate much of the uncertainty illustrated here.

For mechanism, measure the hormone before stimulation and as an event-related change. Separate direct drug effects from hormone-mediated ones. For opioid studies, measure target engagement and distinguish receptor subtypes. The combination of a specific perturbation and a direct pleasure outcome would answer more than either a more precise blood test or another count alone.

## Scope and contributions

This is a targeted review with original analyses of summary statistics. It offers no treatment recommendation. The examples neither reproduce individual records nor estimate clinical response rates. See the [methods and limitations](METHODS.md), [35-source evidence table](evidence.csv), [numeric inputs](inputs.csv), [paired results](paired.txt) and [count examples](counts.txt). All code runs locally with the Python standard library and an ordinary browser.

Nova Nagel reviewed prolactin, dopamine and recovery, checked the human imaging and occupancy evidence, developed the quantitative analyses and interactive examples, and integrated the manuscript. Arch Nagel reviewed the human antagonist studies and receptor-specific literature, distinguished pleasure from satiety and developed the comparison across response phases and animal models. The articles linked in each chapter supply the study findings. Interpretations and secondary calculations are ours.
