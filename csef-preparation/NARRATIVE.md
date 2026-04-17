# Project Narrative Reframe

The biggest change for CSEF: stop treating the null results as failures.
Two unsupported hypotheses aren't a weakness — they're the discovery.

---

## New Title Options

**Old title:** "Fitbit Sleep, Activity, and Heart Rate – Science Fair 2025"
(Generic, doesn't tell you anything about what I found.)

**Proposed titles (pick one):**

1. **"Do Popular Health Assumptions Survive Real Data? Testing Sleep, Activity,
   and Heart Rate Relationships with Fitbit Wearables"**
   → Emphasizes the critical-thinking angle. Signals that I'm *challenging*
   assumptions, not just reporting correlations.

2. **"What 35 Fitbits Reveal About Sleep: Why Common Health Beliefs Don't
   Always Match the Data"**
   → More conversational. Good for grabbing a judge's attention.

3. **"Testing Health Assumptions Against Wearable Data: Sleep Patterns,
   Physical Activity, and Heart Rate in 35 Adults"**
   → More formal/scientific. Clean and descriptive.

**My recommendation:** Option 1. It frames the entire project as an
investigation — and it's the kind of title that makes a judge want to ask
"well, DO they survive?" (Answer: mostly no.)

---

## Reframed Introduction

### The Story in 60 Seconds

Millions of people wear fitness trackers. Health apps tell them "exercise more
to sleep better" and "get enough sleep to keep your heart rate healthy." These
sound like common sense. But are they actually true?

I tested three popular health assumptions using real Fitbit data from 35 adults
over two months:

1. **"Sleep more → lower resting heart rate"** — NOT supported (p = 0.66)
2. **"Meet the WHO exercise guideline → sleep longer"** — NOT supported (p = 0.18)
3. **"People sleep more on weekends"** — SUPPORTED (p = 0.003, +54 min)

Only one of three assumptions held up. The other two — the ones that seem most
"obvious" — collapsed when tested against real data.

That IS the finding. And it matters because health apps are giving
recommendations based on exactly these assumptions to millions of users.

### Why This Matters (the "so what?")

- **For public health:** Simple assumptions like "exercise more → sleep better"
  may not translate to day-to-day wearable data. The relationship is weaker
  and more complex than popular health messaging implies (Kredlow et al., 2015;
  Zhao et al., 2023).

- **For wearable technology:** If the assumed connections between activity,
  sleep, and heart rate don't reliably appear in consumer-grade data, we need
  to think carefully about what health recommendations these devices should
  make.

- **For scientific thinking:** Null results are valuable. They protect us from
  false confidence. Published meta-analyses actually support my findings — the
  exercise-sleep effect is genuinely small (Kredlow et al., 2015), and even
  large randomized trials sometimes find no significant effect (Zhao et al.,
  2023).

---

## Reframed Conclusion

### What I Expected vs. What I Found

I started this project expecting to confirm what health websites and fitness
apps tell us. I thought the data would show clear, strong connections: more
exercise → better sleep → lower heart rate. It seemed obvious.

The data disagreed.

### The Three Key Discoveries

**Discovery 1: Weekend sleep recovery is real and large.**
People slept 54 minutes more on weekends (p = 0.003). This is consistent with
"social jet lag" research (Wittmann et al., 2006) — our social schedules force
us into patterns that don't match our biology, and weekends are when we try
to catch up. Published research suggests this weekend recovery may actually
protect against mortality (Åkerstedt et al., 2019), but the fact that people
NEED to recover signals chronic weekday sleep debt.

**Discovery 2: Common health assumptions don't automatically hold in real data.**
Neither the exercise→sleep connection (p = 0.18) nor the sleep→heart rate
connection (p = 0.66) was statistically significant. Effect sizes were
negligible (Cohen's d < 0.2 for both). This isn't because exercise and sleep
are unrelated — meta-analyses show a real but SMALL effect (Kredlow et al.,
2015). It means the effect is too small to detect in 35 people using
consumer-grade data, which is exactly what matters for real-world health apps.

**Discovery 3: Individual differences dominate everything.**
When I looked at person-level patterns instead of group averages, I found
enormous variation. Some people's activity and sleep were positively correlated;
others showed the opposite. The relationship between sleep and activity
actually reversed direction depending on whether you looked at the group level
or within individuals (Simpson's Paradox). This means one-size-fits-all health
advice is likely to be wrong for many people.

### What I Would Do Next

1. **Collect my own data** — recruit participants directly, control for age,
   sex, and health conditions (all missing from this dataset)
2. **Use newer Fitbit models** with SpO2 and HRV sensors for better sleep
   quality measurement
3. **Focus on sleep CONSISTENCY** — my analysis showed that sleep regularity
   varies hugely between people, and published research says regularity may
   matter more than duration (Windred et al., 2024)
4. **Test personalized models** — instead of "does exercise help sleep ON
   AVERAGE?", ask "for WHICH people does exercise help sleep, and why?"
5. **Add a controlled intervention** — have participants increase activity for
   two weeks and measure the within-person sleep change

### The Bigger Lesson

Science isn't about confirming what we expect. It's about testing ideas
honestly and learning from whatever the data shows — including when it shows
that our assumptions were wrong. Two of my three hypotheses failed, and that
taught me more about health data than three "confirmed" hypotheses would have.

---

## Interview Framing Guide

### Opening (3-4 minutes)

"I tested three common health assumptions using real Fitbit data from 35 adults.
Most people believe that exercising more helps you sleep better and that getting
enough sleep lowers your resting heart rate. I wanted to see if the data
actually supports those beliefs.

The short answer is: mostly no. Only one of my three hypotheses was supported —
people DO sleep about an hour more on weekends, which scientists call 'social
jet lag.' But the expected links between exercise and sleep, and between sleep
and heart rate, did not appear in the data.

That's actually the most interesting finding, because millions of people use
Fitbits and Apple Watches, and the health recommendations these apps make are
based on exactly the kind of assumptions my data didn't support."

### Handling "But your hypotheses failed..."

"Two of my hypotheses were not statistically significant, but that IS a
scientific finding. When I looked at the published research, I found that even
meta-analyses of 66 studies show only a small effect of exercise on sleep
(Kredlow et al., 2015). And a recent meta-analysis of randomized trials found
the overall effect was actually not significant (Zhao et al., 2023).

So my results are consistent with what researchers with much larger samples are
finding. The difference is that I'm testing these assumptions specifically
with consumer wearable data — the kind of data health apps use to make
recommendations to real people."

### If asked "What's the most important thing you learned?"

"That individual differences matter more than group averages. When I analyzed
each person separately, the relationship between activity and sleep actually
reversed direction for different people. Some people slept more after active
days; others slept less. The group average hides this completely.

This means personalized health recommendations — where your Fitbit learns YOUR
patterns — are probably more useful than generic advice like 'exercise 150
minutes a week for better sleep.'"

### If asked about limitations

"The biggest limitation is sample size — 35 people, and only 12 had complete
data for all three variables. That limits statistical power, especially for
detecting small effects. The data also comes from 2016 and was collected
through Amazon Mechanical Turk, so I don't know the participants' ages,
health conditions, or medications.

The Fitbit devices themselves are another limitation — published validation
studies show they overestimate total sleep time and miss some wakefulness
periods (Haghayegh et al., 2019). For my next project, I'd want to collect
my own data with newer devices and known demographics."
