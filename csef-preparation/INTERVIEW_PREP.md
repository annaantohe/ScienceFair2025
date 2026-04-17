# Interview Prep Materials

**Competition:** April 9, 2026
**Format:** Judges visit your display, you talk them through your project (3-4 min), then they ask questions. Minimum 3 judge interviews.

---

## Opening Pitch (2-3 minutes)

Practice this until you can say it naturally without reading:

> Hi, I'm Anna. My project is called "Do Popular Health Assumptions Survive Real Data?"
>
> Millions of people wear Fitbits and Apple Watches. These devices give you health tips like "exercise more to sleep better" or "get enough sleep to lower your heart rate." But I wanted to know: does the data actually support those tips?
>
> I used real Fitbit data from 35 adults collected over two months and tested three hypotheses.
>
> First, I tested whether sleeping seven or more hours leads to a lower resting heart rate the next day. It didn't. The p-value was 0.66 and the effect size was basically zero.
>
> Second, I tested whether people who hit the WHO exercise guideline of 150 vigorous minutes per week sleep longer. They didn't. The active group actually slept a tiny bit less.
>
> Third, I tested whether people sleep more on weekends. They do, by about 54 minutes, with a p-value of 0.003. Researchers call this "social jet lag," where people build up sleep debt during the week and try to catch up on weekends.
>
> So only one out of three assumptions held up. And that IS the finding. It tells us that the health advice built into fitness trackers may not be supported by the data these same devices collect.

**Tips:**
- Make eye contact, not staring at your board
- Point to the relevant figure on your display when you mention each hypothesis
- Pause briefly after "It didn't." for effect
- Sound curious, not rehearsed

---

## Top 15 Judge Questions + Answers

### 1. "Why did you choose this topic?"

"I got a Fitbit and noticed it gives you all these health recommendations. I started wondering whether those recommendations are actually backed up by data. I found a public Fitbit dataset on Kaggle with 35 participants, and I realized I could actually test the assumptions myself."

### 2. "Tell me about your data. Where did it come from?"

"The dataset is from Kaggle. It was collected through Amazon Mechanical Turk in 2016, where 35 adults agreed to share their Fitbit data for two months. It includes daily activity, minute-by-minute sleep records, and second-by-second heart rate data. I merged all of these together to build my analysis datasets."

**If they push:** "The dataset has some limitations. I don't know the participants' ages, health conditions, or medications. And only about 12 people had complete data across all three domains: activity, sleep, and heart rate."

### 3. "Why did you use a t-test?"

"I used Welch's independent two-sample t-test because I was comparing the means of two groups, and I couldn't assume the groups had equal variance. For example, in Hypothesis 1, I compared the average resting heart rate of people who slept less than 6 hours versus people who slept 7 or more hours."

**If they push:** "I also ran dose-response regressions using the continuous data, so my conclusions don't depend on where I drew the group cutoff lines."

### 4. "What is Cohen's d and why did you include it?"

"Cohen's d is an effect size. It tells you how big the difference between two groups is in terms of standard deviations. I included it because a p-value only tells you IF a difference exists, but Cohen's d tells you HOW BIG that difference is. A p-value can be significant just because your sample is large, even if the actual difference is tiny."

**Follow-up they might ask:** "What counts as small, medium, or large?"
"Less than 0.2 is negligible, 0.2 to 0.5 is small, 0.5 to 0.8 is medium, and above 0.8 is large."

### 5. "Your first two hypotheses failed. Isn't that a problem?"

"Not at all. In science, a null result is still a result. It tells you that the assumed relationship either doesn't exist or is too small to detect. When I checked the published research, I found that even meta-analyses with thousands of participants show that the exercise-sleep effect is genuinely small (Kredlow et al., 2015), and a recent meta-analysis of randomized controlled trials found the overall effect was actually not significant (Zhao et al., 2023). So my results match what researchers with much bigger samples are finding."

### 6. "With only 35 people, maybe you just didn't have enough data?"

"That's a fair point, and I thought about that. For Hypothesis 1, the effect size was 0.10, which is negligible. Even if I had 500 people, a difference that small probably wouldn't matter clinically. For Hypothesis 2, the effect size was 0.27, which is small. A power analysis would say I'd need around 200 participants to reliably detect an effect that small. So yes, my sample is limited, but the effect sizes tell me the relationships are weak even in the best case."

### 7. "What is social jet lag?"

"Social jet lag is when your social schedule, like having to wake up early for school or work, doesn't match your body's natural sleep rhythm. During the week, people cut their sleep short, and then on weekends they sleep in to catch up. In my data, participants slept 54 minutes more on weekends, which is a classic sign of social jet lag. The term comes from Wittmann et al. in 2006."

### 8. "How did you handle confounding variables?"

"For Hypothesis 1, I was worried that activity level might be driving the heart rate results instead of sleep. So I ran a partial correlation, controlling for very active minutes, to check whether the sleep-heart rate relationship changed. It stayed non-significant, which means activity wasn't secretly causing the result."

### 9. "What does Simpson's Paradox mean in your project?"

"When I looked at everyone's data together as one group, there was a very weak correlation between activity and sleep. But when I looked at each person individually, some people had a positive relationship (more active days, more sleep) and others had a negative relationship. The group average hid these opposite individual patterns. That's Simpson's Paradox, and it means one-size-fits-all health advice probably doesn't work."

### 10. "What would you do differently if you started over?"

"Three things. First, I'd collect my own data so I'd know the participants' ages, health conditions, and medications. Second, I'd use newer Fitbit or Apple Watch models that have better sensors, like SpO2 and heart rate variability. Third, I'd focus on within-person analysis from the start, looking at how each individual's patterns change day to day, rather than comparing group averages."

### 11. "How accurate are Fitbits? Can you trust this data?"

"Published validation studies show that Fitbits are pretty good at measuring total sleep time but they tend to overestimate it slightly and they miss some wake-up periods during the night (Haghayegh et al., 2019). For heart rate, they're accurate within a few beats per minute for resting measurements. The data isn't perfect, but it's the same quality of data that millions of people use to make health decisions, which is exactly the point of my project."

### 12. "What's the most important thing you learned?"

"That individual differences matter more than group averages. When I analyzed each person separately, the relationship between activity and sleep actually reversed direction for different people. Some slept more after active days, others slept less. This means personalized health recommendations, where your device learns YOUR patterns, would probably be more useful than generic advice."

### 13. "How is your project different from what's already been published?"

"Most published studies use lab-based sleep measurements or controlled interventions. My project specifically tests these assumptions using consumer wearable data, which is what actual health apps use to give advice. If the relationships don't show up in Fitbit data, then the recommendations based on that data might not be reliable."

### 14. "What statistical significance level did you use?"

"I set alpha at 0.05 before running any tests. That means I'd only call a result significant if there was less than a 5% chance of seeing that result by random chance. Only Hypothesis 3 (weekend sleep) met that threshold, with p = 0.003."

### 15. "What real-world impact could your project have?"

"If health apps are giving advice based on assumptions that don't hold up in their own data, then millions of people might be getting recommendations that don't actually help them. My project suggests we need to move toward personalized recommendations that learn each person's individual patterns, instead of generic rules like 'exercise more to sleep better.'"

---

## Tough Question Strategies (AAE Framework)

When a judge asks something hard or something you don't know, use **Acknowledge, Answer, Extend**:

1. **Acknowledge** the question: "That's a great question" or "I thought about that too"
2. **Answer** what you can: give the best answer you have, even if partial
3. **Extend** to something you know well: connect it back to your data or findings

**Example:**
- Judge: "Did you consider using ANOVA instead of t-tests?"
- You: "That's a good point. (Acknowledge) For comparing two groups, a t-test and ANOVA give the same result. I did use ANOVA for my day-of-week analysis where I compared all seven days at once. (Answer) The interesting thing about that analysis was that sleep varied significantly across the week, with a clear dip on weeknights. (Extend)"

**If you genuinely don't know:**
- "I'm not sure about that specific detail, but here's what I do know..."
- "That's something I'd want to look into for my next project."
- Never make something up. Judges respect honesty.

---

## Questions Anna Should Ask Herself Before Competition

Practice answering these out loud (not just in your head):

- [ ] Why did I pick these three hypotheses and not others?
- [ ] What does a p-value actually mean? (Not just "less than 0.05 = significant")
- [ ] Why is an effect size important on top of a p-value?
- [ ] What's the difference between statistical significance and practical significance?
- [ ] If a judge says "your project didn't find anything," how do I respond?
- [ ] Can I explain confidence intervals using simple language?
- [ ] Can I explain Simpson's Paradox with an example from my data?
- [ ] What are the three biggest limitations of my project?
- [ ] What would I do with unlimited time and budget?
- [ ] Why should anyone care about this?

---

## Pocket Binder Quick-Reference

When a judge asks a detailed question, it's impressive to pull out your binder and show them the data. Here's what to include and when to use it:

| Binder Section | When to Pull It Out |
|---|---|
| Full results table (all p-values, Cohen's d, CIs) | "Let me show you the exact numbers..." |
| Correlation heatmap | "Here's how all the variables relate to each other..." |
| Individual spaghetti plots | "This shows how much people vary..." |
| Simpson's Paradox comparison | "Here you can see the direction actually flips..." |
| Sleep consistency analysis | "Some people are very regular sleepers, others aren't..." |
| Day-of-week profile | "Here's the full 7-day pattern..." |
| Literature summary (1-page) | "Published research actually supports this..." |
| Code samples (key analysis steps) | Only if a judge asks about methodology details |

---

## Day-Before Checklist

- [ ] Practice opening pitch 3 times out loud
- [ ] Review all p-values and effect sizes (know them cold)
- [ ] Review the 3 key paper citations (Kredlow 2015, Zhao 2023, Wittmann 2006)
- [ ] Print and organize pocket binder
- [ ] Charge laptop, load notebooks
- [ ] Pick out professional clothes (no jeans)
- [ ] Pack: binder, laptop, USB backup, water, snacks, notebook, pen
- [ ] Set alarm early enough to eat breakfast and not rush
- [ ] Get a good night's sleep (you're literally presenting about sleep!)

---

## Competition Day Timeline

| Time | What's Happening |
|---|---|
| 9:00 AM | Arrive, set up display, pass safety inspection |
| 12:45 PM | Grand Award judging starts (judges visit you) |
| By 3:00 PM | Must complete minimum 3 judge interviews |
| 4:30 PM | Grand Award judging ends |
| 5:00 PM | Judging forms due |
| 5:30-8:00 PM | Best-of-CSEF judging (if selected) |
| April 10, 6:00 PM | Awards Ceremony at Timberline Church |
