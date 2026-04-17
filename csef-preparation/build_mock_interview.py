"""
Build Mock Interview Questions document (.docx).

Comprehensive judge simulation covering every section and figure
on the poster. Organized by poster section so Anna can practice
while standing in front of her board.

Usage:
    python build_mock_interview.py

Output:
    Mock_Interview_Questions.docx
"""

from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUTPUT = Path(__file__).parent / "Mock_Interview_Questions.docx"


def heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1A, 0x56, 0x9E)
    return h


def question(doc, num, text, difficulty="Standard"):
    p = doc.add_paragraph()
    r = p.add_run(f"Q{num}. ")
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x1A, 0x56, 0x9E)
    r.font.name = "Calibri"
    r2 = p.add_run(text)
    r2.font.size = Pt(12)
    r2.font.name = "Calibri"
    r2.bold = True
    # Difficulty tag
    colors = {"Standard": RGBColor(0x55, 0x55, 0x55),
              "Hard": RGBColor(0xE5, 0x3E, 0x3E),
              "Curveball": RGBColor(0xF5, 0xA6, 0x23)}
    tag = doc.add_paragraph()
    tag_run = tag.add_run(f"[{difficulty}]")
    tag_run.font.size = Pt(9)
    tag_run.font.color.rgb = colors.get(difficulty, colors["Standard"])
    tag_run.font.name = "Calibri"
    tag_run.italic = True
    return p


def answer(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    r = p.add_run("Model answer: ")
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(0x2E, 0x7D, 0x32)
    r2 = p.add_run(text)
    r2.font.size = Pt(11)
    r2.font.name = "Calibri"
    p.paragraph_format.space_after = Pt(12)
    return p


def tip(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.3)
    r = p.add_run("Tip: ")
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
    r.italic = True
    r2 = p.add_run(text)
    r2.font.size = Pt(10)
    r2.font.name = "Calibri"
    r2.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
    r2.italic = True
    p.paragraph_format.space_after = Pt(10)


def build():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(4)

    # ── Title ──
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("Mock Interview Questions")
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x1A, 0x56, 0x9E)
    r.font.name = "Calibri"

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = sub.add_run(
        "CSEF 2026 Judge Simulation\n"
        "Anna Antohe | Junior Medicine & Health Sciences\n\n"
        "70 questions organized by poster section.\n"
        "Practice standing in front of your poster and pointing "
        "to the relevant section as you answer."
    )
    r2.font.size = Pt(11)
    r2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    r2.font.name = "Calibri"

    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = info.add_run(
        "Difficulty: [Standard] = likely asked  |  "
        "[Hard] = probing follow-up  |  "
        "[Curveball] = unexpected angle"
    )
    r3.font.size = Pt(10)
    r3.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
    r3.font.name = "Calibri"
    r3.italic = True

    n = 0

    # ════════════════════════════════════════════════════════════
    # SECTION 1: OPENING / GENERAL
    # ════════════════════════════════════════════════════════════
    heading(doc, "1. Opening & General Questions", level=1)
    doc.add_paragraph(
        "These are the first questions judges typically ask. "
        "They want to see if you can explain the big picture clearly."
    ).italic = True

    n += 1
    question(doc, n, "Can you walk me through your project in about two minutes?")
    answer(doc,
        "Use your opening pitch. Hit the three hypotheses, the key results "
        "(two not supported, one supported), and the main takeaway: common "
        "health assumptions don't always hold in real wearable data.")
    tip(doc, "Point to the poster as you talk. Touch the hypothesis boxes, "
        "then the results figures, then the discussion.")

    n += 1
    question(doc, n, "Why did you choose this topic?")
    answer(doc,
        "I got a Fitbit and noticed it gives all these health recommendations. "
        "I started wondering whether those recommendations are actually backed "
        "up by data. I found a public Fitbit dataset on Kaggle and realized I "
        "could test the assumptions myself.")

    n += 1
    question(doc, n, "What is the single most important finding of your project?")
    answer(doc,
        "That individual differences matter more than group averages. The "
        "relationship between activity and sleep actually reversed direction "
        "for different people, which is called Simpson's Paradox. This means "
        "one-size-fits-all health advice probably doesn't work.")

    n += 1
    question(doc, n,
        "If you had to explain your project to a 5th grader, how would you?",
        "Curveball")
    answer(doc,
        "Fitbits tell you things like 'exercise more and you'll sleep better.' "
        "I checked if that's actually true by looking at real data from 35 "
        "people. Turns out, two of the three things Fitbits tell you didn't "
        "hold up. People DO sleep more on weekends, but exercising more didn't "
        "make people sleep longer, and sleeping more didn't lower heart rate.")

    n += 1
    question(doc, n, "What makes your project different from a school report?")
    answer(doc,
        "I didn't just summarize what other people found. I took real data, "
        "ran my own statistical tests, and got results that I had to interpret. "
        "Two of my hypotheses failed, which was surprising, and I had to figure "
        "out what that meant by comparing to published research.")

    # ════════════════════════════════════════════════════════════
    # SECTION 2: RESEARCH QUESTION & INTRODUCTION
    # ════════════════════════════════════════════════════════════
    heading(doc, "2. Research Question & Introduction", level=1)
    doc.add_paragraph(
        "Judges will test whether you understand the background "
        "and motivation."
    ).italic = True

    n += 1
    question(doc, n, "What is your research question, in one sentence?")
    answer(doc,
        "Do the health relationships that fitness trackers assume between "
        "sleep, exercise, and heart rate actually hold up when tested against "
        "real wearable data?")

    n += 1
    question(doc, n, "Why should anyone care about this question?")
    answer(doc,
        "Because millions of people wear fitness trackers and make health "
        "decisions based on the advice these devices give. If that advice "
        "isn't supported by the data, people might be making changes to their "
        "lives that don't actually help them.")

    n += 1
    question(doc, n,
        "You mention Kredlow et al. (2015). What did that study find?")
    answer(doc,
        "It was a meta-analysis of 66 studies on the relationship between "
        "exercise and sleep. They found that exercise has only a small effect "
        "on total sleep time and sleep efficiency. This was important for my "
        "project because it explains why my Hypothesis 2 was not supported. "
        "Even with thousands of participants, the effect is small.")

    n += 1
    question(doc, n,
        "What about Zhao et al. (2023)?", "Hard")
    answer(doc,
        "That was a meta-analysis of 11 randomized controlled trials "
        "looking at whether physical activity interventions improve sleep. "
        "They found the overall effect was actually not statistically "
        "significant, with a tiny effect size of d = 0.02. This supports "
        "my null result.")

    n += 1
    question(doc, n, "What is social jet lag?")
    answer(doc,
        "Social jet lag is when your social schedule, like school or work, "
        "doesn't match your body's natural sleep rhythm. During the week you "
        "cut sleep short, and on weekends you sleep in to catch up. The term "
        "comes from Wittmann et al. in 2006. My data showed participants slept "
        "54 minutes more on weekends, which is a classic sign of social jet lag.")

    n += 1
    question(doc, n,
        "How is your project connected to the published research you cited?",
        "Hard")
    answer(doc,
        "My null results actually match what researchers with much larger "
        "samples found. Kredlow showed the exercise-sleep effect is small, "
        "Zhao showed it's often not significant in RCTs, and my data confirms "
        "this pattern in consumer wearable data specifically. My weekend sleep "
        "finding matches Wittmann's social jet lag research. My sleep "
        "consistency analysis connects to Windred et al. (2024), who showed "
        "that sleep regularity predicts mortality better than duration.")

    # ════════════════════════════════════════════════════════════
    # SECTION 3: MATERIALS & METHODS
    # ════════════════════════════════════════════════════════════
    heading(doc, "3. Materials & Methods", level=1)
    doc.add_paragraph(
        "Judges love to probe methodology. This is where you show "
        "you understand HOW you did the science, not just what you found."
    ).italic = True

    n += 1
    question(doc, n, "Tell me about your dataset. Where did it come from?")
    answer(doc,
        "It's a public Fitbit dataset from Kaggle, originally collected "
        "through Amazon Mechanical Turk in 2016. 35 adults agreed to share "
        "their Fitbit data for about two months. It includes daily activity "
        "logs, minute-by-minute sleep records, and second-by-second heart "
        "rate data. I merged all of these together by participant ID and date.")

    n += 1
    question(doc, n, "Why didn't you collect your own data?", "Hard")
    answer(doc,
        "Using a public dataset let me start analyzing right away with a "
        "sample size of 35, which would have been hard to recruit on my own. "
        "The tradeoff is that I don't know the participants' ages, health "
        "conditions, or medications. For my next project, I would collect my "
        "own data so I could control for those variables.")

    n += 1
    question(doc, n, "Not all 35 people had all the data, right?")
    answer(doc,
        "Right. 35 had activity data, but only 24 had sleep data, only 15 "
        "had heart rate data, and only about 12 had all three. This is a "
        "real limitation, especially for Hypothesis 1 where I needed both "
        "sleep and heart rate. I was transparent about this in my poster.")

    n += 1
    question(doc, n, "Why did you use a t-test?")
    answer(doc,
        "I used Welch's independent two-sample t-test because I was comparing "
        "the means of two groups and couldn't assume equal variance between "
        "them. For example, in Hypothesis 1 I compared the average resting "
        "heart rate of people who slept under 6 hours versus those who slept "
        "7 or more hours.")

    n += 1
    question(doc, n,
        "Could you have used a different test? Like ANOVA or Mann-Whitney?",
        "Hard")
    answer(doc,
        "For two groups, ANOVA gives the same result as a t-test. I did use "
        "ANOVA for my day-of-week analysis where I compared all seven days at "
        "once. As for Mann-Whitney, that's a non-parametric test. I used "
        "Welch's t-test because it's robust even with non-normal data and "
        "unequal sample sizes, which is what I had.")

    n += 1
    question(doc, n, "What is Cohen's d and why did you include it?")
    answer(doc,
        "Cohen's d is an effect size that measures how big the difference "
        "between two groups is, in units of standard deviations. I included "
        "it because a p-value only tells you IF a difference exists, but "
        "Cohen's d tells you HOW BIG it is. For Hypothesis 1, d = 0.10 told "
        "me the difference was negligible even if I had thousands of people.")

    n += 1
    question(doc, n, "What do the effect size categories mean?")
    answer(doc,
        "Less than 0.2 is negligible, 0.2 to 0.5 is small, 0.5 to 0.8 is "
        "medium, and above 0.8 is large. My three hypotheses had effect sizes "
        "of 0.10, 0.27, and 0.23, so negligible, small, and small.")

    n += 1
    question(doc, n, "What is a 95% confidence interval?")
    answer(doc,
        "It's a range around the average where the true population value "
        "probably falls. If I say sleep is 7.2 hours with a 95% CI of 6.9 "
        "to 7.5, I'm 95% confident the real average is somewhere in that "
        "range. On my bar charts, the error bars show these CIs. When error "
        "bars for two groups overlap a lot, the groups probably aren't "
        "meaningfully different.")

    n += 1
    question(doc, n, "What does 'alpha = 0.05' mean?")
    answer(doc,
        "It's the cutoff I set BEFORE running any tests. It means I'd only "
        "call a result significant if there was less than a 5% chance of "
        "getting that result by random chance. Setting it ahead of time is "
        "called 'a priori' testing. It's important because if you pick your "
        "cutoff after seeing results, you could cheat by moving the bar.")

    n += 1
    question(doc, n, "What is partial correlation and why did you use it?",
             "Hard")
    answer(doc,
        "Partial correlation measures the relationship between two variables "
        "after removing the influence of a third. I used it for Hypothesis 1 "
        "because I was worried that physical activity might be the real reason "
        "some people had lower heart rates, not sleep. After controlling for "
        "activity, the sleep-heart rate relationship stayed non-significant, "
        "which told me activity wasn't secretly causing the result.")

    n += 1
    question(doc, n,
        "What is dose-response analysis and why did you run it?")
    answer(doc,
        "Instead of splitting people into just two groups like 'good sleep' "
        "and 'short sleep,' dose-response uses the full continuous data. I "
        "ran linear regression and also split into quartiles. This way my "
        "conclusions don't depend on where I drew the arbitrary group cutoff. "
        "If the group comparison and the dose-response agree, the finding is "
        "more trustworthy.")

    n += 1
    question(doc, n,
        "You used Python. Did anyone help you with the code?")
    answer(doc,
        "My dad helped me learn Python and set up the analysis environment. "
        "I wrote the code for loading data, cleaning it, and running the "
        "statistical tests. The libraries I used are pandas for data "
        "processing, matplotlib and seaborn for graphs, and scipy for the "
        "statistical tests.")
    tip(doc, "Be honest. Judges respect transparency about help. "
        "The key is that you understand what the code does.")

    # ════════════════════════════════════════════════════════════
    # SECTION 4: FIGURE-BY-FIGURE (POSTER CENTER)
    # ════════════════════════════════════════════════════════════
    heading(doc, "4. Results Figures (Poster Center Panel)", level=1)
    doc.add_paragraph(
        "Judges will point to specific figures and ask you to explain them. "
        "Practice pointing to each figure and describing what you see."
    ).italic = True

    # -- H1 Figure --
    heading(doc, "Figure: H1 Sleep Groups vs. Resting Heart Rate", level=2)

    n += 1
    question(doc, n,
        "Walk me through this chart. What am I looking at?")
    answer(doc,
        "This bar chart shows three groups based on how much people slept: "
        "under 6 hours, 6 to 7 hours, and 7 or more hours. The y-axis is "
        "resting heart rate in beats per minute. The error bars are 95% "
        "confidence intervals. You can see the bars are almost the same "
        "height, and the error bars overlap heavily. That tells you visually "
        "that there's no meaningful difference between the groups.")

    n += 1
    question(doc, n,
        "The p-value is 0.66. What does that actually mean here?")
    answer(doc,
        "It means there's a 66% chance of seeing a difference this large "
        "or larger just from random chance alone. That's way above my 0.05 "
        "cutoff, so I can't say the groups are different. Basically, the "
        "data looks like there's no relationship between sleep duration "
        "and next-day resting heart rate.")

    n += 1
    question(doc, n,
        "Cohen's d is 0.10. Why does that matter when p is already "
        "non-significant?", "Hard")
    answer(doc,
        "Because someone could argue that maybe I just didn't have enough "
        "data. But d = 0.10 means the difference is negligible, only one-tenth "
        "of a standard deviation. Even if I had 500 or 1000 people, a "
        "difference that tiny probably wouldn't matter clinically. The effect "
        "size tells me this isn't just a power problem.")

    n += 1
    question(doc, n,
        "How did you calculate resting heart rate? Fitbits give you "
        "second-by-second data.", "Hard")
    answer(doc,
        "I used the 15th percentile method. For each person each day, I took "
        "all their heart rate readings and found the 15th percentile value. "
        "This captures the lowest readings during rest while filtering out "
        "occasional noise. I also required at least 20 readings per day "
        "to count that day.")

    # -- H2 Figure --
    heading(doc, "Figure: H2 Activity Groups vs. Sleep Duration", level=2)

    n += 1
    question(doc, n,
        "Explain this figure. What were you comparing?")
    answer(doc,
        "I compared average weekly sleep between two groups: people who got "
        "less than 150 minutes of vigorous activity per week versus those "
        "who got 150 or more. 150 minutes is the WHO guideline. The bars "
        "show the averages with 95% CI error bars. The more-active group "
        "actually slept slightly less, not more, but the difference wasn't "
        "significant (p = 0.18).")

    n += 1
    question(doc, n,
        "Why 150 minutes? Is that cutoff arbitrary?")
    answer(doc,
        "150 minutes per week of vigorous activity is the World Health "
        "Organization guideline for adults. I chose it because it's the "
        "standard recommendation that fitness trackers use. But I also "
        "ran dose-response regression using the continuous minutes data, "
        "so my conclusion doesn't depend on that specific cutoff.")

    n += 1
    question(doc, n,
        "The active group slept LESS. What do you make of that?",
        "Curveball")
    answer(doc,
        "It was a small, non-significant difference, so I wouldn't read "
        "too much into the direction. But it's actually consistent with "
        "some published research. Falck et al. (2021) described the "
        "'athlete's sleep paradox,' where very active people sometimes "
        "sleep less because they have less available time or because "
        "exercise late in the day can delay sleep onset.")

    # -- H3 Figures --
    heading(doc, "Figures: H3 Weekend vs. Weekday + Weekly Profile",
            level=2)

    n += 1
    question(doc, n,
        "This was your significant result. Walk me through it.")
    answer(doc,
        "The left chart shows weekend vs. weekday average sleep. Participants "
        "slept about 54 minutes longer on weekends, and the difference was "
        "significant with p = 0.003 and Cohen's d = 0.23. The error bars "
        "barely overlap, which you can see visually. The right chart shows "
        "the full 7-day profile of sleep and activity, so you can see the "
        "rhythm across the whole week.")

    n += 1
    question(doc, n,
        "54 minutes seems like a lot. Is it clinically meaningful?")
    answer(doc,
        "The effect size was d = 0.23, which is technically 'small.' But "
        "54 minutes of extra sleep is actually quite meaningful in everyday "
        "life. Published research shows that weekend sleep recovery may "
        "protect against mortality. The combination of a statistically "
        "significant p-value, a reasonable effect size, AND clinical "
        "relevance makes this a solid finding.")

    n += 1
    question(doc, n,
        "On the weekly profile chart, what pattern do you see?")
    answer(doc,
        "You can see sleep dips during the weekdays and peaks on Saturday "
        "and Sunday. Activity stays relatively flat across the week, which "
        "is actually important because it means the weekend sleep increase "
        "isn't caused by exercising less on weekends. Weekend activity was "
        "statistically unchanged (p = 0.81).")

    n += 1
    question(doc, n,
        "You said activity was unchanged on weekends. Why does that matter?",
        "Hard")
    answer(doc,
        "Because if people exercised less on weekends AND slept more, you "
        "could argue the extra sleep was just because they were less tired. "
        "But activity stayed the same, which means the extra sleep is more "
        "likely driven by the social jet lag effect: people have more freedom "
        "to sleep according to their natural rhythm on weekends.")

    # -- Correlation Heatmap --
    heading(doc, "Figure: Correlation Heatmap", level=2)

    n += 1
    question(doc, n, "What does this heatmap show?")
    answer(doc,
        "It shows the Pearson correlation between every pair of health "
        "variables in my dataset. Each cell contains an r value from -1 to "
        "+1. Dark brown means strong positive correlation, dark blue means "
        "strong negative, and white means close to zero. The diagonal is all "
        "1.00 because every variable correlates perfectly with itself.")

    n += 1
    question(doc, n,
        "What is the most important thing you see in this heatmap?")
    answer(doc,
        "The top row and leftmost column. That's sleep. Almost every value "
        "is close to zero: -0.08 with very active minutes, -0.03 with "
        "fairly active minutes, -0.14 with total steps. This means sleep is "
        "largely independent of physical activity. If fitness trackers assume "
        "these are connected, the data doesn't support that.")

    n += 1
    question(doc, n,
        "I see -0.67 between sleep and sedentary time. Doesn't that "
        "mean sitting causes bad sleep?", "Hard")
    answer(doc,
        "Not necessarily. That -0.67 is the strongest correlation on the "
        "chart, but a lot of it is probably math. If you sleep 5 hours, "
        "you have 19 waking hours to sit. If you sleep 9 hours, you only "
        "have 15. The two variables compete for the same 24 hours, so "
        "they're almost forced to be negatively correlated. This is an "
        "example of why correlation doesn't equal causation.")

    n += 1
    question(doc, n,
        "What does Pearson r actually measure?", "Hard")
    answer(doc,
        "It measures how well a straight line fits the relationship between "
        "two variables. It ranges from -1 to +1. It only captures linear "
        "relationships, so if the real pattern is curved, Pearson r could "
        "be low even when a strong relationship exists. It's also "
        "sensitive to outliers.")

    n += 1
    question(doc, n,
        "Can you square any of these correlations to tell me something?",
        "Hard")
    answer(doc,
        "Yes, r-squared tells you the percentage of variation explained. "
        "For sleep vs. very active minutes, r = -0.08, so r-squared = "
        "0.006, meaning activity explains less than 1% of the variation "
        "in sleep. That's essentially nothing. Even the strongest one, "
        "sedentary vs. sleep at r = -0.67, gives r-squared = 0.45, and "
        "much of that is the 24-hour constraint I mentioned.")

    # -- Sleep Consistency --
    heading(doc, "Figure: Sleep Consistency", level=2)

    n += 1
    question(doc, n, "What does this figure show?")
    answer(doc,
        "I calculated how consistent each person's sleep was by looking at "
        "the standard deviation of their nightly sleep. Then I split people "
        "into 'consistent' sleepers with low variability and 'variable' "
        "sleepers with high variability. This figure compares those two "
        "groups on health outcomes.")

    n += 1
    question(doc, n,
        "Why did you look at sleep consistency and not just sleep duration?")
    answer(doc,
        "Because published research by Windred et al. (2024) showed that "
        "sleep regularity is actually a stronger predictor of mortality "
        "than sleep duration. Phillips et al. (2017) found irregular "
        "sleepers had worse academic performance even when they slept the "
        "same total amount. So consistency might matter more than quantity.")

    n += 1
    question(doc, n,
        "How did you measure consistency? What metric?", "Hard")
    answer(doc,
        "I used two metrics. Standard deviation of nightly sleep hours for "
        "each person, and coefficient of variation (CV), which is SD divided "
        "by mean. CV is fairer because it accounts for the person's average. "
        "Someone sleeping 6 hours with SD of 1 hour is relatively more "
        "variable than someone sleeping 8 hours with the same SD.")

    # -- Simpson's Paradox --
    heading(doc, "Figure: Simpson's Paradox", level=2)

    n += 1
    question(doc, n,
        "What is Simpson's Paradox and what does this figure show?")
    answer(doc,
        "Simpson's Paradox is when a trend that appears in the overall "
        "group disappears or reverses when you look at individuals "
        "separately. In my data, the overall correlation between steps "
        "and sleep was close to zero. But when I looked at each person "
        "individually, some had a positive relationship and others had "
        "a negative one. The opposite patterns averaged out to near zero.")

    n += 1
    question(doc, n,
        "Can you give me a simple example of Simpson's Paradox?",
        "Curveball")
    answer(doc,
        "Imagine two runners. Runner A runs more on days they sleep more. "
        "Runner B runs more on days they sleep less. If you combine their "
        "data into one group, the positive and negative patterns cancel "
        "out and it looks like there's no relationship. But for each "
        "individual, there IS a clear pattern. My data shows exactly this "
        "with activity and sleep.")

    n += 1
    question(doc, n,
        "What does this mean for health advice?")
    answer(doc,
        "It means that generic advice like 'exercise more to sleep better' "
        "is probably right for some people and wrong for others. The group "
        "average hides this. Personalized health recommendations, where "
        "your device learns YOUR individual patterns, would be more useful.")

    # -- Recovery Analysis --
    heading(doc, "Figure: Recovery Analysis", level=2)

    n += 1
    question(doc, n, "What does this figure show?")
    answer(doc,
        "This is the dose-response recovery analysis. I split days into "
        "quartiles based on activity level and then looked at how much "
        "people slept that night. If there were a recovery effect, you'd "
        "expect sleep to increase as activity goes up. But the pattern "
        "is essentially flat, meaning high-activity days don't lead to "
        "more sleep that night.")

    n += 1
    question(doc, n,
        "Did you check the reverse direction too? Does sleep predict "
        "next-day activity?", "Hard")
    answer(doc,
        "Yes, I tested both directions. I checked whether tonight's sleep "
        "predicts tomorrow's activity AND whether today's activity predicts "
        "tonight's sleep. Neither direction showed a significant relationship. "
        "This tells me the lack of connection goes both ways.")

    n += 1
    question(doc, n,
        "How is this different from a regular group comparison?")
    answer(doc,
        "The regular group comparison in Hypothesis 2 compared different "
        "people: active people vs. inactive people. The recovery analysis "
        "is within-person: it compares the SAME person on active days vs. "
        "rest days. Within-person design is more powerful because it "
        "automatically controls for all the differences between people.")

    # ════════════════════════════════════════════════════════════
    # SECTION 5: RESULTS AT A GLANCE TABLE
    # ════════════════════════════════════════════════════════════
    heading(doc, "5. Results Summary Table", level=1)

    n += 1
    question(doc, n,
        "Looking at your results table, two out of three hypotheses "
        "failed. Isn't that a problem?")
    answer(doc,
        "Not at all. In science, a null result is still a result. My null "
        "results match what researchers with much larger samples found. "
        "The exercise-sleep effect is genuinely small even in meta-analyses "
        "of 66 studies. Finding that common assumptions don't hold up is "
        "arguably MORE interesting than confirming what everyone already "
        "expects.")

    n += 1
    question(doc, n,
        "If you could only report one number from this table, which "
        "would it be and why?", "Curveball")
    answer(doc,
        "Cohen's d for Hypothesis 1: 0.10. Because it tells the whole story. "
        "The p-value of 0.66 says 'not significant' but someone could argue "
        "that's a sample size problem. But d = 0.10 says the difference is "
        "negligible, only one-tenth of a standard deviation. Even with "
        "unlimited data, this effect wouldn't matter. That's a stronger "
        "statement than p alone.")

    n += 1
    question(doc, n,
        "Why is p = 0.003 significant but p = 0.18 is not?")
    answer(doc,
        "My cutoff was 0.05, set before I ran any tests. 0.003 is below "
        "0.05, meaning there's only a 0.3% chance of seeing that weekend "
        "sleep difference by random chance. 0.18 means there's an 18% "
        "chance, which is too high to rule out randomness.")

    # ════════════════════════════════════════════════════════════
    # SECTION 6: DISCUSSION
    # ════════════════════════════════════════════════════════════
    heading(doc, "6. Discussion & Interpretation", level=1)

    n += 1
    question(doc, n,
        "Your Discussion has three 'discoveries.' Which one surprised "
        "you the most?")
    answer(doc,
        "Discovery 3: that individual differences dominate. I expected some "
        "variation between people, but I didn't expect the relationship to "
        "completely reverse direction. Some people slept more after active "
        "days, others slept less. The group average hid all of this.")

    n += 1
    question(doc, n,
        "You say health assumptions 'don't hold.' But maybe your "
        "sample is just too small?", "Hard")
    answer(doc,
        "That's a fair point and I thought about it carefully. For "
        "Hypothesis 1, the effect size was 0.10, which is negligible. "
        "Even with 500 people, that difference wouldn't matter clinically. "
        "For Hypothesis 2, d = 0.27 is small, and I'd need about 200 "
        "participants to detect it. So yes, my sample limits power, but "
        "the effect sizes tell me the relationships are weak even in the "
        "best case. And published meta-analyses with thousands of "
        "participants find the same thing.")

    n += 1
    question(doc, n,
        "What does your project add that the published meta-analyses "
        "don't already tell us?", "Hard")
    answer(doc,
        "The meta-analyses used lab-based studies with controlled "
        "interventions. My project tests these assumptions specifically "
        "with consumer wearable data, which is what actual health apps "
        "use. If the relationships don't even show up in Fitbit data, "
        "then the recommendations based on that data might not work.")

    n += 1
    question(doc, n,
        "Are you saying fitness trackers are useless?", "Curveball")
    answer(doc,
        "Not at all. Fitness trackers are great at tracking your activity, "
        "sleep patterns, and heart rate. The data itself is useful. What "
        "I'm questioning is the generic health ADVICE they give based on "
        "assumed connections. The trackers should learn your individual "
        "patterns instead of applying the same rules to everyone.")

    # ════════════════════════════════════════════════════════════
    # SECTION 7: REAL-WORLD IMPLICATIONS
    # ════════════════════════════════════════════════════════════
    heading(doc, "7. Real-World Implications", level=1)

    n += 1
    question(doc, n, "What real-world impact could your project have?")
    answer(doc,
        "If health apps are giving advice based on assumptions that don't "
        "hold up, millions of people might be getting unreliable "
        "recommendations. My project suggests we need personalized "
        "recommendations that learn each person's individual patterns.")

    n += 1
    question(doc, n,
        "If you could present your results to Fitbit engineers, what "
        "would you tell them?", "Curveball")
    answer(doc,
        "I'd say: your devices collect great data, but the generic advice "
        "you give isn't well supported by that same data. Instead of telling "
        "everyone 'exercise more to sleep better,' build algorithms that "
        "learn each user's personal activity-sleep pattern. For some people "
        "exercise helps sleep, for others it doesn't. Your device has enough "
        "data to figure out which type each user is.")

    n += 1
    question(doc, n,
        "You mention null results are valuable. Explain why.")
    answer(doc,
        "Because they protect us from false confidence. If I had just "
        "confirmed all three hypotheses, it would have been less interesting "
        "and less useful. The null results tell us that common health "
        "intuitions don't always survive real testing. That's important for "
        "anyone designing health apps, making public health policy, or "
        "just deciding how to live their life.")

    # ════════════════════════════════════════════════════════════
    # SECTION 8: LIMITATIONS
    # ════════════════════════════════════════════════════════════
    heading(doc, "8. Limitations", level=1)
    doc.add_paragraph(
        "Good scientists acknowledge their weaknesses. Judges are "
        "VERY impressed when students can honestly discuss limitations."
    ).italic = True

    n += 1
    question(doc, n, "What are the biggest limitations of your project?")
    answer(doc,
        "First, it's a secondary dataset so I didn't control the collection. "
        "Second, only 12 to 15 people had heart rate data, which limits "
        "power. Third, Fitbits overestimate sleep by 7 to 67 minutes "
        "compared to lab-grade polysomnography. Fourth, I don't know "
        "participants' ages, health conditions, or medications. Fifth, "
        "Fitbit owners might already be more health-conscious than average.")

    n += 1
    question(doc, n,
        "Fitbits aren't perfectly accurate. How does that affect your "
        "results?", "Hard")
    answer(doc,
        "Published validation studies show Fitbits tend to overestimate "
        "total sleep time and miss some awake periods. But the measurement "
        "error is roughly the same for everyone, so while the absolute "
        "numbers might be off, the relative comparisons between groups "
        "should still be valid. And this is exactly the kind of data "
        "that health apps use to give advice, which is the point of "
        "my project.")

    n += 1
    question(doc, n,
        "Could the results be different with a newer Fitbit?", "Hard")
    answer(doc,
        "Possibly. Newer models have better sensors including SpO2 and "
        "heart rate variability, which would give more precise "
        "measurements. But the fundamental question, whether group-level "
        "health assumptions hold in individual wearable data, would "
        "probably give similar results. The published meta-analyses using "
        "much better equipment found the same small effects.")

    n += 1
    question(doc, n,
        "The data is from 2016. Is it still relevant?", "Curveball")
    answer(doc,
        "The technology has improved, but the biological relationships "
        "haven't changed. Sleep, exercise, and heart rate work the same "
        "way they did in 2016. And the meta-analyses I compared to span "
        "decades of research. The main limitation isn't the year but the "
        "sample size and lack of demographics.")

    # ════════════════════════════════════════════════════════════
    # SECTION 9: FUTURE DIRECTIONS
    # ════════════════════════════════════════════════════════════
    heading(doc, "9. Conclusion & Future Directions", level=1)

    n += 1
    question(doc, n, "What would you do differently if you started over?")
    answer(doc,
        "Three things. First, collect my own data with known demographics. "
        "Second, use newer devices with HRV and SpO2 sensors. Third, "
        "focus on within-person analysis from the start rather than group "
        "comparisons, because my project showed that individual patterns "
        "are where the interesting findings are.")

    n += 1
    question(doc, n, "What would you do next if you had another year?")
    answer(doc,
        "I'd run a controlled intervention. Recruit maybe 30 people, have "
        "them wear smartwatches for a month of normal life, then increase "
        "activity for two weeks, and measure the within-person sleep change. "
        "That would give me causal evidence instead of just correlations.")

    n += 1
    question(doc, n,
        "You mention personalized models. How would that actually work?",
        "Hard")
    answer(doc,
        "You'd build a model for each individual user using their own "
        "historical data. After a few weeks of data, the device could learn "
        "whether THIS person sleeps better after active days or not. Then "
        "it could give advice that's specific to them instead of generic. "
        "My Simpson's Paradox analysis shows why this matters: the same "
        "advice would help some users and hurt others.")

    n += 1
    question(doc, n,
        "What is the single sentence conclusion of your project?")
    answer(doc,
        "Common health assumptions built into fitness trackers do not "
        "always hold up when tested against real wearable data, and "
        "individual differences are too large for one-size-fits-all "
        "health advice to work.")

    # ════════════════════════════════════════════════════════════
    # SECTION 10: CURVEBALL / UNEXPECTED
    # ════════════════════════════════════════════════════════════
    heading(doc, "10. Curveball Questions", level=1)
    doc.add_paragraph(
        "Judges sometimes throw unexpected questions to see how you "
        "think on your feet. Use the AAE framework: Acknowledge, "
        "Answer, Extend."
    ).italic = True

    n += 1
    question(doc, n,
        "Did you consider Bonferroni correction for multiple testing?",
        "Curveball")
    answer(doc,
        "I tested three hypotheses, so with Bonferroni I'd need p < 0.017. "
        "Hypothesis 3 at p = 0.003 still passes even with that correction. "
        "The two null results stay null regardless. So the correction "
        "wouldn't change any of my conclusions.")

    n += 1
    question(doc, n,
        "What if the people who slept less were also sicker? You "
        "don't know their health status.", "Curveball")
    answer(doc,
        "That's exactly right, and it's one of my biggest limitations. "
        "Unknown health conditions could confound the results. For example, "
        "someone with a medical condition might sleep less AND have a higher "
        "heart rate, which would create a spurious correlation. This is "
        "why I'd want to collect my own data with known demographics for "
        "the next project.")

    n += 1
    question(doc, n,
        "Is this really a science project if you didn't do an "
        "experiment?", "Curveball")
    answer(doc,
        "Yes. Observational studies are a valid and important type of "
        "science. Epidemiology, astronomy, and ecology all rely heavily "
        "on observational data. My project is an observational study with "
        "statistical hypothesis testing. The key is that I stated my "
        "hypotheses before testing, used appropriate statistical methods, "
        "and was honest about the limitations of not having a controlled "
        "experiment.")

    n += 1
    question(doc, n,
        "If your results are the same as published meta-analyses, "
        "what's the point?", "Curveball")
    answer(doc,
        "Two things make it different. First, I tested these specifically "
        "with consumer wearable data, not lab equipment. That matters "
        "because health apps make recommendations based on this type of "
        "data. Second, I found Simpson's Paradox in the individual-level "
        "patterns, which most published studies don't analyze. That's a "
        "novel contribution.")

    n += 1
    question(doc, n,
        "What's one thing you'd change about your poster right now?",
        "Curveball")
    answer(doc,
        "Be honest. Maybe you'd add a data flow diagram, or make one "
        "figure bigger, or add a line of explanation. Judges ask this to "
        "see if you're reflective. Don't say 'nothing,' and don't say "
        "'everything.' Pick one specific, thoughtful improvement.")
    tip(doc, "Have an honest answer ready. Something like: 'I'd add a "
        "small diagram showing the data pipeline from raw CSVs to final "
        "analysis, so judges can see the workflow at a glance.'")

    n += 1
    question(doc, n,
        "What was the hardest part of this project?", "Curveball")
    answer(doc,
        "Be genuine here. Maybe it was learning to merge three different "
        "datasets by ID and date. Maybe it was accepting that two of your "
        "hypotheses failed. Maybe it was understanding what a p-value "
        "really means versus what you thought it meant before.")

    n += 1
    question(doc, n,
        "Is there an ethical concern with using people's Fitbit data?",
        "Curveball")
    answer(doc,
        "The participants consented to share their data through Amazon "
        "Mechanical Turk, and the dataset was de-identified before being "
        "made public. I have no way to identify any individual. Since it's "
        "a public, de-identified dataset, no IRB review was required. But "
        "I'm aware that wearable data can be sensitive and I only used "
        "it for group-level analysis.")

    n += 1
    question(doc, n,
        "What grade are you in? Have you taken a statistics class?",
        "Curveball")
    answer(doc,
        "I'm in 8th grade. I haven't taken a formal statistics class, "
        "but I learned the statistical concepts for this project through "
        "research and with help from my dad. I can explain every test I "
        "used and why I chose it.")
    tip(doc, "Don't apologize for your age or experience. Judges are "
        "impressed that an 8th grader can discuss effect sizes and "
        "Simpson's Paradox.")

    # ════════════════════════════════════════════════════════════
    # APPENDIX: QUICK REFERENCE CARD
    # ════════════════════════════════════════════════════════════
    doc.add_page_break()
    heading(doc, "Quick Reference: Numbers to Know Cold", level=1)
    doc.add_paragraph(
        "Memorize these before the competition. If a judge asks for "
        "a specific number, you should be able to say it without "
        "looking at the poster."
    ).italic = True

    numbers = [
        ("Sample size", "35 participants total"),
        ("Data overlap", "Activity: 35 | Sleep: 24 | HR: 15 | All three: 12"),
        ("Data period", "March to May 2016, about 2 months"),
        ("H1 result", "p = 0.66, Cohen's d = 0.10 (negligible)"),
        ("H2 result", "p = 0.18, Cohen's d = 0.27 (small)"),
        ("H3 result", "p = 0.003, Cohen's d = 0.23 (small)"),
        ("Weekend sleep gain", "+54 minutes"),
        ("Weekend activity", "Unchanged (p = 0.81)"),
        ("Alpha level", "0.05, set a priori"),
        ("Strongest correlation", "Sleep vs. Sedentary: r = -0.67"),
        ("Sleep vs. activity correlation", "r = -0.08 (near zero)"),
        ("Kredlow et al.", "2015, meta-analysis of 66 studies, small exercise-sleep effect"),
        ("Zhao et al.", "2023, 11 RCTs, exercise-sleep NOT significant, d = 0.02"),
        ("Wittmann et al.", "2006, coined 'social jet lag'"),
        ("Windred et al.", "2024, sleep regularity predicts mortality better than duration"),
        ("Haghayegh et al.", "2019, Fitbit overestimates sleep by 7-67 min"),
        ("Fitbit validation", "Good for total sleep, overestimates, misses some wake periods"),
        ("Statistical tests used",
         "Welch's t-test, ANOVA, Pearson correlation, partial correlation, "
         "linear regression, paired t-test, Cohen's d, 95% CIs"),
    ]

    table = doc.add_table(rows=len(numbers) + 1, cols=2)
    table.style = "Light Shading Accent 1"
    hdr = table.rows[0]
    hdr.cells[0].text = "Topic"
    hdr.cells[1].text = "Know This"
    for i, (topic, value) in enumerate(numbers):
        row = table.rows[i + 1]
        row.cells[0].text = topic
        row.cells[1].text = value

    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
                    run.font.name = "Calibri"

    doc.save(str(OUTPUT))
    print(f"Created: {OUTPUT}")
    print(f"Total questions: {n}")


if __name__ == "__main__":
    build()
