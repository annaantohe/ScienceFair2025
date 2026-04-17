"""
Build the Interview Prep document (.docx).

Generates a printable interview prep guide for CSEF competition.

Usage:
    python build_interview_prep.py

Output:
    Interview_Prep.docx  (in this directory)
"""

from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUTPUT = Path(__file__).parent / "Interview_Prep.docx"


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)
    return h


def add_body(doc, text, bold=False, italic=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = "Calibri"
    run.bold = bold
    run.italic = italic
    return p


def add_quote(doc, text):
    """Add an indented quote block."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.right_indent = Inches(0.3)
    run = p.add_run(text)
    run.font.size = Pt(10.5)
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    run.italic = True
    return p


def add_qa(doc, number, question, answer, followup=None):
    """Add a numbered question-answer pair."""
    p = doc.add_paragraph()
    q_run = p.add_run(f"{number}. \"{question}\"")
    q_run.font.size = Pt(11)
    q_run.font.name = "Calibri"
    q_run.bold = True
    q_run.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)

    a = doc.add_paragraph()
    a.paragraph_format.left_indent = Inches(0.3)
    a_run = a.add_run(answer)
    a_run.font.size = Pt(10.5)
    a_run.font.name = "Calibri"

    if followup:
        f = doc.add_paragraph()
        f.paragraph_format.left_indent = Inches(0.3)
        f_run = f.add_run(f"If they push: {followup}")
        f_run.font.size = Pt(10)
        f_run.font.name = "Calibri"
        f_run.italic = True
        f_run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)


def add_checkbox(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(f"\u2610  {text}")
    run.font.size = Pt(10.5)
    run.font.name = "Calibri"
    return p


def build():
    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)

    # ── Title ──
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("Interview Prep Guide")
    r.font.size = Pt(22)
    r.font.name = "Calibri"
    r.bold = True
    r.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = sub.add_run(
        "CSEF 2026  |  April 9, 2026\n"
        "Anna Antohe  |  Junior Medicine & Health Sciences"
    )
    r2.font.size = Pt(11)
    r2.font.name = "Calibri"
    r2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = info.add_run(
        "Format: Judges visit your display, you walk them through your project "
        "(2-3 min), then they ask questions. Minimum 3 judge interviews."
    )
    r3.font.size = Pt(10)
    r3.font.name = "Calibri"
    r3.italic = True
    r3.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # ── Opening Pitch ──
    add_heading(doc, "Opening Pitch (2-3 minutes)", level=1)
    add_body(doc, "Practice this until you can say it naturally without reading:", italic=True, size=10)

    add_quote(doc,
        "Hi, I'm Anna. My project is called \"Do Popular Health Assumptions "
        "Survive Real Data?\"\n\n"
        "Millions of people wear Fitbits and Apple Watches. These devices give "
        "you health tips like \"exercise more to sleep better\" or \"get enough "
        "sleep to keep your heart rate healthy.\" But I wanted to know: does the "
        "data actually support those tips?\n\n"
        "I used real Fitbit data from 35 adults collected over two months and "
        "tested three hypotheses.\n\n"
        "First, I tested whether sleeping seven or more hours leads to a lower "
        "resting heart rate the next day. It didn't. The p-value was 0.66 and "
        "the effect size was basically zero.\n\n"
        "Second, I tested whether people who hit the WHO exercise guideline of "
        "150 vigorous minutes per week sleep longer. They didn't. The active "
        "group actually slept a tiny bit less.\n\n"
        "Third, I tested whether people sleep more on weekends. They do, by "
        "about 54 minutes, with a p-value of 0.003. Researchers call this "
        "\"social jet lag,\" where people build up sleep debt during the week "
        "and try to catch up on weekends.\n\n"
        "So only one out of three assumptions held up. And that IS the finding. "
        "It tells us that the health advice built into fitness trackers may not "
        "be supported by the data these same devices collect."
    )

    tips = doc.add_paragraph()
    tips_run = tips.add_run(
        "Tips: Make eye contact. Point to your figures when you mention each "
        "hypothesis. Pause after \"It didn't\" for effect. Sound curious, not rehearsed."
    )
    tips_run.font.size = Pt(9.5)
    tips_run.font.name = "Calibri"
    tips_run.italic = True
    tips_run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)

    # ── Q&A ──
    add_heading(doc, "Top 15 Judge Questions + Answers", level=1)

    add_qa(doc, 1, "Why did you choose this topic?",
        "I got a Fitbit and noticed it gives you all these health recommendations. "
        "I started wondering whether those recommendations are actually backed up "
        "by data. I found a public Fitbit dataset on Kaggle with 35 participants, "
        "and I realized I could actually test the assumptions myself.")

    add_qa(doc, 2, "Tell me about your data. Where did it come from?",
        "The dataset is from Kaggle. It was collected through Amazon Mechanical "
        "Turk in 2016, where 35 adults agreed to share their Fitbit data for two "
        "months. It includes daily activity, minute-by-minute sleep records, and "
        "second-by-second heart rate data. I merged all of these together to build "
        "my analysis datasets.",
        "The dataset has some limitations. I don't know the participants' ages, "
        "health conditions, or medications. And only about 12 people had complete "
        "data across all three domains: activity, sleep, and heart rate.")

    add_qa(doc, 3, "Why did you use a t-test?",
        "I used Welch's independent two-sample t-test because I was comparing "
        "the means of two groups, and I couldn't assume the groups had equal "
        "variance. For example, in Hypothesis 1, I compared the average resting "
        "heart rate of people who slept less than 6 hours versus people who slept "
        "7 or more hours.",
        "I also ran dose-response regressions using the continuous data, so my "
        "conclusions don't depend on where I drew the group cutoff lines.")

    add_qa(doc, 4, "What is Cohen's d and why did you include it?",
        "Cohen's d is an effect size. It tells you how big the difference "
        "between two groups is in terms of standard deviations. I included it "
        "because a p-value only tells you IF a difference exists, but Cohen's d "
        "tells you HOW BIG that difference is. A p-value can be significant just "
        "because your sample is large, even if the actual difference is tiny.",
        "What counts as small, medium, or large? Less than 0.2 is negligible, "
        "0.2 to 0.5 is small, 0.5 to 0.8 is medium, and above 0.8 is large.")

    add_qa(doc, 5, "Your first two hypotheses failed. Isn't that a problem?",
        "Not at all. In science, a null result is still a result. It tells you "
        "that the assumed relationship either doesn't exist or is too small to "
        "detect. When I checked the published research, I found that even "
        "meta-analyses with thousands of participants show that the exercise-sleep "
        "effect is genuinely small (Kredlow et al., 2015), and a recent "
        "meta-analysis of randomized controlled trials found the overall effect "
        "was actually not significant (Zhao et al., 2023). So my results match "
        "what researchers with much bigger samples are finding.")

    add_qa(doc, 6, "With only 35 people, maybe you just didn't have enough data?",
        "That's a fair point, and I thought about that. For Hypothesis 1, the "
        "effect size was 0.10, which is negligible. Even if I had 500 people, a "
        "difference that small probably wouldn't matter clinically. For "
        "Hypothesis 2, the effect size was 0.27, which is small. A power analysis "
        "would say I'd need around 200 participants to reliably detect an effect "
        "that small. So yes, my sample is limited, but the effect sizes tell me "
        "the relationships are weak even in the best case.")

    add_qa(doc, 7, "What is social jet lag?",
        "Social jet lag is when your social schedule, like having to wake up "
        "early for school or work, doesn't match your body's natural sleep "
        "rhythm. During the week, people cut their sleep short, and then on "
        "weekends they sleep in to catch up. In my data, participants slept 54 "
        "minutes more on weekends, which is a classic sign of social jet lag. "
        "The term comes from Wittmann et al. in 2006.")

    add_qa(doc, 8, "How did you handle confounding variables?",
        "For Hypothesis 1, I was worried that activity level might be driving "
        "the heart rate results instead of sleep. So I ran a partial correlation, "
        "controlling for very active minutes, to check whether the sleep-heart "
        "rate relationship changed. It stayed non-significant, which means "
        "activity wasn't secretly causing the result.")

    add_qa(doc, 9, "What does Simpson's Paradox mean in your project?",
        "When I looked at everyone's data together as one group, there was a "
        "very weak correlation between activity and sleep. But when I looked at "
        "each person individually, some people had a positive relationship (more "
        "active days, more sleep) and others had a negative relationship. The "
        "group average hid these opposite individual patterns. That's Simpson's "
        "Paradox, and it means one-size-fits-all health advice probably doesn't "
        "work.")

    add_qa(doc, 10, "What would you do differently if you started over?",
        "Three things. First, I'd collect my own data so I'd know the "
        "participants' ages, health conditions, and medications. Second, I'd use "
        "newer Fitbit or Apple Watch models that have better sensors, like SpO2 "
        "and heart rate variability. Third, I'd focus on within-person analysis "
        "from the start, looking at how each individual's patterns change day to "
        "day, rather than comparing group averages.")

    add_qa(doc, 11, "How accurate are Fitbits? Can you trust this data?",
        "Published validation studies show that Fitbits are pretty good at "
        "measuring total sleep time but they tend to overestimate it slightly and "
        "they miss some wake-up periods during the night (Haghayegh et al., "
        "2019). For heart rate, they're accurate within a few beats per minute "
        "for resting measurements. The data isn't perfect, but it's the same "
        "quality of data that millions of people use to make health decisions, "
        "which is exactly the point of my project.")

    add_qa(doc, 12, "What's the most important thing you learned?",
        "That individual differences matter more than group averages. When I "
        "analyzed each person separately, the relationship between activity and "
        "sleep actually reversed direction for different people. Some slept more "
        "after active days, others slept less. This means personalized health "
        "recommendations, where your device learns YOUR patterns, would probably "
        "be more useful than generic advice.")

    add_qa(doc, 13, "How is your project different from what's already been published?",
        "Most published studies use lab-based sleep measurements or controlled "
        "interventions. My project specifically tests these assumptions using "
        "consumer wearable data, which is what actual health apps use to give "
        "advice. If the relationships don't show up in Fitbit data, then the "
        "recommendations based on that data might not be reliable.")

    add_qa(doc, 14, "What statistical significance level did you use?",
        "I set alpha at 0.05 before running any tests. That means I'd only call "
        "a result significant if there was less than a 5% chance of seeing that "
        "result by random chance. Only Hypothesis 3 (weekend sleep) met that "
        "threshold, with p = 0.003.")

    add_qa(doc, 15, "What real-world impact could your project have?",
        "If health apps are giving advice based on assumptions that don't hold "
        "up in their own data, then millions of people might be getting "
        "recommendations that don't actually help them. My project suggests we "
        "need to move toward personalized recommendations that learn each "
        "person's individual patterns, instead of generic rules like \"exercise "
        "more to sleep better.\"")

    # ── AAE Framework ──
    add_heading(doc, "Tough Question Strategy: AAE Framework", level=1)

    add_body(doc,
        "When a judge asks something hard or something you don't know, use "
        "Acknowledge, Answer, Extend:", bold=True)

    doc.add_paragraph("Acknowledge the question: \"That's a great question\" or \"I thought about that too\"",
                       style="List Bullet")
    doc.add_paragraph("Answer what you can: give the best answer you have, even if partial",
                       style="List Bullet")
    doc.add_paragraph("Extend to something you know well: connect it back to your data or findings",
                       style="List Bullet")

    add_body(doc, "Example:", bold=True, size=10.5)
    add_quote(doc,
        "Judge: \"Did you consider using ANOVA instead of t-tests?\"\n\n"
        "You: \"That's a good point. For comparing two groups, a t-test and "
        "ANOVA give the same result. I did use ANOVA for my day-of-week analysis "
        "where I compared all seven days at once. The interesting thing about "
        "that analysis was that sleep varied significantly across the week, with "
        "a clear dip on weeknights.\"")

    add_body(doc, "If you genuinely don't know:", bold=True, size=10.5)
    doc.add_paragraph("\"I'm not sure about that specific detail, but here's what I do know...\"",
                       style="List Bullet")
    doc.add_paragraph("\"That's something I'd want to look into for my next project.\"",
                       style="List Bullet")
    doc.add_paragraph("Never make something up. Judges respect honesty.",
                       style="List Bullet")

    # ── Self-Quiz ──
    add_heading(doc, "Self-Quiz (Practice Out Loud)", level=1)
    add_body(doc, "Answer these out loud, not just in your head:", italic=True, size=10)

    questions = [
        "Why did I pick these three hypotheses and not others?",
        "What does a p-value actually mean? (Not just \"less than 0.05 = significant\")",
        "Why is an effect size important on top of a p-value?",
        "What's the difference between statistical significance and practical significance?",
        "If a judge says \"your project didn't find anything,\" how do I respond?",
        "Can I explain confidence intervals using simple language?",
        "Can I explain Simpson's Paradox with an example from my data?",
        "What are the three biggest limitations of my project?",
        "What would I do with unlimited time and budget?",
        "Why should anyone care about this?",
    ]
    for q in questions:
        add_checkbox(doc, q)

    # ── Pocket Binder Guide ──
    add_heading(doc, "Pocket Binder Quick-Reference", level=1)
    add_body(doc,
        "When a judge asks a detailed question, it's impressive to pull out "
        "your binder and show them the data.", size=10.5)

    table = doc.add_table(rows=9, cols=2)
    table.style = "Light Shading Accent 1"
    hdr = table.rows[0]
    hdr.cells[0].text = "Binder Section"
    hdr.cells[1].text = "When to Pull It Out"
    rows = [
        ("Full results table (p-values, Cohen's d, CIs)", "\"Let me show you the exact numbers...\""),
        ("Correlation heatmap", "\"Here's how all the variables relate...\""),
        ("Individual spaghetti plots", "\"This shows how much people vary...\""),
        ("Simpson's Paradox comparison", "\"The direction actually flips...\""),
        ("Sleep consistency analysis", "\"Some people are regular sleepers, others aren't...\""),
        ("Day-of-week profile", "\"Here's the full 7-day pattern...\""),
        ("Literature summary (1 page)", "\"Published research supports this...\""),
        ("Code samples", "Only if a judge asks about methodology details"),
    ]
    for i, (section, when) in enumerate(rows):
        row = table.rows[i + 1]
        row.cells[0].text = section
        row.cells[1].text = when

    # ── Day-Before Checklist ──
    add_heading(doc, "Day-Before Checklist", level=1)

    checklist = [
        "Practice opening pitch 3 times out loud",
        "Review all p-values and effect sizes (know them cold)",
        "Review the 3 key paper citations (Kredlow 2015, Zhao 2023, Wittmann 2006)",
        "Print and organize pocket binder",
        "Charge laptop, load notebooks",
        "Pick out professional clothes (no jeans)",
        "Pack: binder, laptop, USB backup, water, snacks, notebook, pen",
        "Set alarm early enough to eat breakfast and not rush",
        "Get a good night's sleep (you're presenting about sleep!)",
    ]
    for item in checklist:
        add_checkbox(doc, item)

    # ── Competition Day Timeline ──
    add_heading(doc, "Competition Day Timeline", level=1)

    table2 = doc.add_table(rows=8, cols=2)
    table2.style = "Light Shading Accent 1"
    table2.rows[0].cells[0].text = "Time"
    table2.rows[0].cells[1].text = "What's Happening"
    timeline = [
        ("9:00 AM", "Arrive, set up display, pass safety inspection"),
        ("12:45 PM", "Grand Award judging starts (judges visit you)"),
        ("By 3:00 PM", "Must complete minimum 3 judge interviews"),
        ("4:30 PM", "Grand Award judging ends"),
        ("5:00 PM", "Judging forms due"),
        ("5:30-8:00 PM", "Best-of-CSEF judging (if selected)"),
        ("April 10, 6 PM", "Awards Ceremony at Timberline Church"),
    ]
    for i, (time, event) in enumerate(timeline):
        row = table2.rows[i + 1]
        row.cells[0].text = time
        row.cells[1].text = event

    doc.save(str(OUTPUT))
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    build()
