# Literature Review — Key Papers for My Fitbit Project

I read these papers to understand what scientists already know about the
relationship between physical activity, sleep, and heart rate — and to put my
own findings in context. The biggest surprise was how much the published
research actually supports what I found: the connection between exercise and
sleep is **way weaker** than most people assume.

---

## 1. Core Papers (cite in report)

### 1A. Sleep Regularity Matters More Than Duration

**Phillips AJK, Clerx WM, O'Brien CS, et al. (2017)**
"Irregular sleep/wake patterns are associated with poorer academic performance
and delayed circadian and sleep/wake timing."
*Scientific Reports*, 7(1), 3216.
DOI: [10.1038/s41598-017-03171-4](https://doi.org/10.1038/s41598-017-03171-4)

This paper introduced the **Sleep Regularity Index (SRI)** — a way to measure
how consistent someone's sleep schedule is from day to day. They studied 61
college students for 30 days using actigraphy (wrist-worn trackers, similar to
Fitbits). The key finding: irregular sleepers had worse academic performance
(r = 0.37, p < 0.004) and shifted circadian rhythms, **independent of total
sleep duration**. This is exactly why I added sleep consistency analysis to my
project — it's not just about *how much* you sleep, but *how regularly*.

**Why I cite this:** It's the foundational paper for the idea that sleep
regularity is a health metric worth measuring, and it validates using
wearable-derived consistency measures (like the SD/CV I calculated).

---

**Windred DP, Burns AC, Lane JM, et al. (2024)**
"Sleep regularity is a stronger predictor of mortality risk than sleep
duration: a prospective cohort study."
*Sleep*, 47(1), zsad253.
DOI: [10.1093/sleep/zsad253](https://doi.org/10.1093/sleep/zsad253)

This massive study (~60,000 adults from the UK Biobank) used accelerometer data
and found that sleep regularity predicted **all-cause mortality better than
sleep duration**. The most regular sleepers had 20–48% lower mortality risk. For
cancer mortality: 16–39% lower. For cardiometabolic mortality: 22–57% lower.
All after adjusting for how many hours people actually slept.

**Why I cite this:** It's the strongest evidence that sleep consistency
(exactly what I measured with per-person standard deviation) is a meaningful
health indicator — possibly *more* meaningful than total sleep time. This
supports my decision to go beyond just comparing group averages.

---

### 1B. The Exercise-Sleep Connection Is Weaker Than You'd Think

**Kredlow MA, Capozzoli MC, Hearon BA, Calkins AW, Otto MW (2015)**
"The effects of physical activity on sleep: a meta-analytic review."
*Journal of Behavioral Medicine*, 38(3), 427–449.
DOI: [10.1007/s10865-015-9617-6](https://doi.org/10.1007/s10865-015-9617-6)

This meta-analysis of **66 studies** found that exercise has only **small**
effects on total sleep time and sleep efficiency, and **small-to-medium**
effects on how quickly you fall asleep. Exercise intensity didn't significantly
change the results. This was eye-opening for me — the effect exists but it's
much smaller than I expected based on popular health advice.

**Why I cite this:** My Hypothesis 1 (people meeting the 150-min activity
guideline sleep differently) was NOT supported. This meta-analysis explains
why: even across 66 studies, the effect size is small. My sample of 35 people
simply wasn't large enough to detect such a small effect — and that's a
completely normal scientific outcome.

---

### 1C. Social Jet Lag and Weekend Sleep Recovery

**Wittmann M, Dinich J, Merrow M, Roenneberg T (2006)**
"Social jetlag: misalignment of biological and social time."
*Chronobiology International*, 23(1–2), 497–509.
DOI: [10.1080/07420520500545979](https://doi.org/10.1080/07420520500545979)

This is the paper that coined the term **"social jet lag"** — the mismatch
between your biological clock and your socially imposed schedule (work, school).
They surveyed 501 people and found that "night owls" had the biggest
weekday-weekend sleep gaps because they're forced to wake up early on workdays
but sleep in on weekends. Social jet lag was also linked to stimulant use.

**Why I cite this:** My strongest finding (weekends +54 min, p = 0.003) is
a textbook example of social jet lag. The weekday-weekend gap I measured isn't
just "people being lazy on weekends" — it reflects a real mismatch between
biology and society that has documented health consequences.

---

**Åkerstedt T, Ghilotti F, Grotta A, et al. (2019)**
"Sleep duration and mortality — does weekend sleep matter?"
*Journal of Sleep Research*, 28(1), e12712.
DOI: [10.1111/jsr.12712](https://doi.org/10.1111/jsr.12712)

In a cohort of **43,880 people** followed for 13 years, short sleepers (≤5
hours) who compensated with longer weekend sleep showed **no increased
mortality** compared to consistent 7-hour sleepers. But consistently short
sleepers had 65% higher mortality. This suggests weekend catch-up sleep might
actually protect you — but the fact that you *need* it signals chronic sleep
debt.

**Why I cite this:** This reframes my weekend sleep finding. The 54-minute
weekend increase I found isn't just a pattern — it likely represents people
recovering from weekday sleep debt. That's both reassuring (recovery helps) and
concerning (the debt exists in the first place).

---

### 1D. Wearable Data: What Fitbits Can and Can't Do

**Haghayegh S, Khoshnevis S, Smolensky MH, Diller KR, Castriotta RJ (2019)**
"Accuracy of wristband Fitbit models in assessing sleep: systematic review
and meta-analysis."
*Journal of Medical Internet Research*, 21(11), e16273.
DOI: [10.2196/16273](https://doi.org/10.2196/16273)

This review compared Fitbits to polysomnography (the gold-standard sleep
test done in a lab). Early Fitbit models overestimated total sleep time by
7–67 minutes and underestimated wakefulness. Sensitivity for detecting sleep
was good (0.95–0.96) but specificity for detecting wake was lower (0.58–0.69).
Translation: Fitbits are good at knowing when you're asleep, but less reliable
at catching brief awakenings.

**Why I cite this:** I need to be honest about my data's limitations. Fitbit
sleep data is useful for detecting broad patterns (like my weekday-weekend
finding) but may not be accurate enough for subtle differences. This could
partly explain why my sleep-heart rate hypothesis wasn't supported — the
measurement noise might mask a real but small effect.

---

**Brinton JE, Keating MD, Ortiz AM, Evenson KR, Furberg RD (2017)**
"Establishing linkages between distributed survey responses and consumer
wearable device datasets: a pilot protocol."
*JMIR Research Protocols*, 6(4), e66.
DOI: [10.2196/resprot.6513](https://doi.org/10.2196/resprot.6513)

This paper describes the actual study that produced my dataset. Thirty
participants were recruited through Amazon Mechanical Turk and connected their
personal Fitbit devices to a data collection platform called Fitabase. Data was
collected March–May 2016. The resulting de-identified dataset was published on
Zenodo and later uploaded to Kaggle, which is where I found it.

**Why I cite this:** This is the source of my data. Citing it shows I know
exactly where my data comes from and understand the collection methodology.
It also helps me discuss limitations: the sample was recruited online (not
random), relatively small (30–35 users), and lacks demographic information
like age, sex, or health conditions.

---

## 2. Supporting Papers (know for interview, cite if space allows)

### Sleep Regularity and Cardiovascular Risk

**Huang T, Mariani S, Redline S (2020)**
"Sleep irregularity and risk of cardiovascular events: the Multi-Ethnic Study
of Atherosclerosis."
*Journal of the American College of Cardiology*, 75(9), 991–999.
DOI: [10.1016/j.jacc.2019.12.054](https://doi.org/10.1016/j.jacc.2019.12.054)

Among 1,992 adults wearing wrist actigraphs, those with the most irregular
sleep (SD > 120 min) had **more than double** the cardiovascular event risk.
Every 1-hour increase in sleep variability raised metabolic abnormality risk
by up to 27%. This strengthens the case that sleep consistency (which I
measured) is clinically relevant.

### Exercise-Sleep Meta-Analysis (Non-Significant Overall)

**Zhao H, Lu C, Yi C (2023)**
"Effects of physical activity on sleep quality: a systematic review and
meta-analysis of randomized controlled trials."
*International Journal of Environmental Research and Public Health*, 20(3), 1864.
DOI: [10.3390/ijerph20031864](https://doi.org/10.3390/ijerph20031864)

Across 11 RCTs (3,599 participants), the **overall effect of physical activity
on sleep was NOT statistically significant** (d = 0.02, p = 0.15). High-
intensity activity showed no significant sleep effect. This directly validates
my null finding on Hypothesis 1.

### The Exercise-Sleep Paradox

**Falck RS, Stamatakis E, Liu-Ambrose T (2021)**
"The athlete's sleep paradox."
*British Journal of Sports Medicine*, 55(16), 887–888.
DOI: [10.1136/bjsports-2020-103835](https://doi.org/10.1136/bjsports-2020-103835)

Athletes who far exceed 150 minutes of activity per week often have **worse**
sleep than the general population. The dose-response curve may be an inverted-U:
moderate activity helps, but extremes don't help more. This challenges the
simple "more exercise = better sleep" assumption.

### Social Jet Lag and Obesity

**Roenneberg T, Allebrandt KV, Merrow M, Vetter C (2012)**
"Social jetlag and obesity."
*Current Biology*, 22(10), 939–943.
DOI: [10.1016/j.cub.2012.03.038](https://doi.org/10.1016/j.cub.2012.03.038)

Social jet lag is independently associated with higher BMI — the irregularity
itself (not just short sleep) has metabolic consequences. Extends the social
jet lag framework established by Wittmann et al. (2006).

### Daily Bidirectional Activity-Sleep Associations

**Atoui S, Chevance G, Romain AJ, et al. (2021)**
"Daily associations between sleep and physical activity: a systematic review
and meta-analysis."
*Sleep Medicine Reviews*, 57, 101426.
DOI: [10.1016/j.smrv.2021.101426](https://doi.org/10.1016/j.smrv.2021.101426)

Across 33 studies, daily bidirectional associations between sleep and physical
activity were **not supported** — the day-to-day link is weak and inconsistent.
This is relevant to my Recovery Analysis where I tested whether high-activity
days are followed by longer sleep (and vice versa).

---

## 3. How These Papers Connect to My Findings

| My Finding | Papers That Support It |
|------------|----------------------|
| **Weekend sleep +54 min (p = 0.003)** | Wittmann 2006 (social jet lag framework), Åkerstedt 2019 (weekend recovery protects against mortality) |
| **No activity→sleep difference (H1 null)** | Kredlow 2015 (small effect sizes), Zhao 2023 (non-significant overall), Falck 2021 (non-linear relationship) |
| **No sleep→heart rate relationship (H3 null)** | Haghayegh 2019 (Fitbit measurement noise), Kredlow 2015 (weak effects require large samples) |
| **Sleep consistency varies hugely between people** | Phillips 2017 (SRI framework), Windred 2024 (regularity predicts mortality), Huang 2020 (irregularity → CVD risk) |
| **Individual variation dominates group patterns** | Atoui 2021 (weak within-person effects), Phillips 2017 (individual differences in regularity) |
| **Data source and limitations** | Brinton 2017 (dataset methodology), Haghayegh 2019 (Fitbit accuracy bounds) |

---

## 4. Key Quotes for the Report

> "Sleep regularity, as measured by the sleep regularity index, is a stronger
> predictor of mortality risk than sleep duration." — Windred et al. (2024)

> "The effects of physical activity on sleep are small." — Kredlow et al. (2015)

> "Social jetlag refers to the discrepancy between social and biological time."
> — Wittmann et al. (2006)

> "Wrist-worn consumer sleep-tracking devices are convenient and economical
> means for assessing sleep but are not a substitute for PSG." — Haghayegh et al. (2019)

---

## 5. Full Reference List (APA format)

1. Åkerstedt, T., Ghilotti, F., Grotta, A., Zhao, H., Adami, H.-O., Trolle-Lagerros, Y., & Bellocco, R. (2019). Sleep duration and mortality — does weekend sleep matter? *Journal of Sleep Research*, 28(1), e12712. https://doi.org/10.1111/jsr.12712

2. Atoui, S., Chevance, G., Romain, A. J., Kingsbury, C., Lachance, J. P., & Bernard, P. (2021). Daily associations between sleep and physical activity: A systematic review and meta-analysis. *Sleep Medicine Reviews*, 57, 101426. https://doi.org/10.1016/j.smrv.2021.101426

3. Brinton, J. E., Keating, M. D., Ortiz, A. M., Evenson, K. R., & Furberg, R. D. (2017). Establishing linkages between distributed survey responses and consumer wearable device datasets: A pilot protocol. *JMIR Research Protocols*, 6(4), e66. https://doi.org/10.2196/resprot.6513

4. Falck, R. S., Stamatakis, E., & Liu-Ambrose, T. (2021). The athlete's sleep paradox. *British Journal of Sports Medicine*, 55(16), 887–888. https://doi.org/10.1136/bjsports-2020-103835

5. Haghayegh, S., Khoshnevis, S., Smolensky, M. H., Diller, K. R., & Castriotta, R. J. (2019). Accuracy of wristband Fitbit models in assessing sleep: Systematic review and meta-analysis. *Journal of Medical Internet Research*, 21(11), e16273. https://doi.org/10.2196/16273

6. Huang, T., Mariani, S., & Redline, S. (2020). Sleep irregularity and risk of cardiovascular events: The Multi-Ethnic Study of Atherosclerosis. *Journal of the American College of Cardiology*, 75(9), 991–999. https://doi.org/10.1016/j.jacc.2019.12.054

7. Kredlow, M. A., Capozzoli, M. C., Hearon, B. A., Calkins, A. W., & Otto, M. W. (2015). The effects of physical activity on sleep: A meta-analytic review. *Journal of Behavioral Medicine*, 38(3), 427–449. https://doi.org/10.1007/s10865-015-9617-6

8. Phillips, A. J. K., Clerx, W. M., O'Brien, C. S., Sano, A., Barger, L. K., Picard, R. W., Lockley, S. W., Klerman, E. B., & Czeisler, C. A. (2017). Irregular sleep/wake patterns are associated with poorer academic performance and delayed circadian and sleep/wake timing. *Scientific Reports*, 7(1), 3216. https://doi.org/10.1038/s41598-017-03171-4

9. Roenneberg, T., Allebrandt, K. V., Merrow, M., & Vetter, C. (2012). Social jetlag and obesity. *Current Biology*, 22(10), 939–943. https://doi.org/10.1016/j.cub.2012.03.038

10. Windred, D. P., Burns, A. C., Lane, J. M., Saxena, R., Rutter, M. K., Cain, S. W., & Phillips, A. J. K. (2024). Sleep regularity is a stronger predictor of mortality risk than sleep duration: A prospective cohort study. *Sleep*, 47(1), zsad253. https://doi.org/10.1093/sleep/zsad253

11. Wittmann, M., Dinich, J., Merrow, M., & Roenneberg, T. (2006). Social jetlag: Misalignment of biological and social time. *Chronobiology International*, 23(1–2), 497–509. https://doi.org/10.1080/07420520500545979

12. Zhao, H., Lu, C., & Yi, C. (2023). Effects of physical activity on sleep quality: A systematic review and meta-analysis of randomized controlled trials. *International Journal of Environmental Research and Public Health*, 20(3), 1864. https://doi.org/10.3390/ijerph20031864
