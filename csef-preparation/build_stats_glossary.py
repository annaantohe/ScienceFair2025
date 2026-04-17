"""
Build the Statistical Tools Glossary (.docx).

Generates a kid-friendly reference of every statistical method
used in the CSEF project, with definitions and motivations.

Usage:
    python build_stats_glossary.py

Output:
    Statistical_Tools_Glossary.docx  (in this directory)
"""

from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUTPUT = Path(__file__).parent / "Statistical_Tools_Glossary.docx"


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


def add_tool(doc, name, what_it_is, why_i_used_it, where_i_used_it):
    """Add a statistical tool entry."""
    # Tool name
    p_name = doc.add_paragraph()
    r = p_name.add_run(name)
    r.font.size = Pt(12)
    r.font.name = "Calibri"
    r.bold = True
    r.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)

    # What it is
    p1 = doc.add_paragraph()
    p1.paragraph_format.left_indent = Inches(0.2)
    label1 = p1.add_run("What it is: ")
    label1.font.size = Pt(10.5)
    label1.font.name = "Calibri"
    label1.bold = True
    body1 = p1.add_run(what_it_is)
    body1.font.size = Pt(10.5)
    body1.font.name = "Calibri"

    # Why I used it
    p2 = doc.add_paragraph()
    p2.paragraph_format.left_indent = Inches(0.2)
    label2 = p2.add_run("Why I used it: ")
    label2.font.size = Pt(10.5)
    label2.font.name = "Calibri"
    label2.bold = True
    body2 = p2.add_run(why_i_used_it)
    body2.font.size = Pt(10.5)
    body2.font.name = "Calibri"

    # Where I used it
    p3 = doc.add_paragraph()
    p3.paragraph_format.left_indent = Inches(0.2)
    p3.paragraph_format.space_after = Pt(12)
    label3 = p3.add_run("Where I used it: ")
    label3.font.size = Pt(10.5)
    label3.font.name = "Calibri"
    label3.bold = True
    body3 = p3.add_run(where_i_used_it)
    body3.font.size = Pt(10.5)
    body3.font.name = "Calibri"
    body3.italic = True
    body3.font.color.rgb = RGBColor(0x66, 0x66, 0x66)


def build():
    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(4)

    # ── Title ──
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("Statistical Tools Used in My Project")
    r.font.size = Pt(22)
    r.font.name = "Calibri"
    r.bold = True
    r.font.color.rgb = RGBColor(0x2C, 0x3E, 0x50)

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = sub.add_run(
        "Do Popular Health Assumptions Survive Real Data?\n"
        "Anna Antohe  |  Junior Medicine & Health Sciences  |  CSEF 2026"
    )
    r2.font.size = Pt(11)
    r2.font.name = "Calibri"
    r2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    intro = doc.add_paragraph()
    intro.paragraph_format.space_before = Pt(8)
    r3 = intro.add_run(
        "This document lists every statistical tool I used in my project, "
        "explains what each one does in plain language, and describes why "
        "I chose it. I organized them into five groups: describing the data, "
        "comparing groups, measuring relationships, handling tricky situations, "
        "and advanced techniques."
    )
    r3.font.size = Pt(10.5)
    r3.font.name = "Calibri"

    # ═══════════════════════════════════════════════════════════════
    # SECTION 1: Describing the Data
    # ═══════════════════════════════════════════════════════════════
    add_heading(doc, "1. Describing the Data", level=1)
    add_body(doc,
        "Before running any tests, I needed to understand what the data "
        "looked like. These tools helped me summarize and describe my data.",
        italic=True, size=10)

    add_tool(doc,
        "Mean (Average)",
        "You add up all the values and divide by how many there are. "
        "It gives you one number that represents the \"middle\" of the data.",
        "I needed a single number to represent each group. For example, "
        "what is the average resting heart rate of people who slept 7+ hours?",
        "Every analysis in the project. All group comparisons start with the mean.")

    add_tool(doc,
        "Standard Deviation (SD)",
        "A number that tells you how spread out the data is around the mean. "
        "A small SD means most values are close to the average. A large SD "
        "means the values are more spread out.",
        "I needed to know how much people varied from each other. If "
        "everyone's sleep was almost the same, SD would be small. If people "
        "ranged from 4 hours to 10 hours, SD would be large. This matters "
        "because more spread-out data makes it harder to find real differences.",
        "All hypothesis tests and summary tables.")

    add_tool(doc,
        "Standard Error (SE)",
        "Standard error tells you how much the average itself might wiggle "
        "if you took a different sample of people. It equals SD divided by "
        "the square root of the sample size. Bigger samples give smaller SEs, "
        "meaning you can trust the average more.",
        "I used SE to build confidence intervals around my group averages. "
        "It tells the reader how precise my estimates are.",
        "Confidence interval calculations, error bars on all bar charts.")

    add_tool(doc,
        "95% Confidence Interval (CI)",
        "A range around the average where the true value probably falls. "
        "If I say the average sleep is 7.2 hours with a 95% CI of 6.9 to 7.5, "
        "that means I'm 95% confident the real average for the whole population "
        "is somewhere between 6.9 and 7.5 hours.",
        "I wanted to show not just the average, but how certain I am about "
        "that average. The error bars on my bar charts are 95% CIs. If the "
        "error bars for two groups overlap a lot, the groups probably aren't "
        "that different.",
        "Stats Award figure, all bar charts with error bars.")

    add_tool(doc,
        "Coefficient of Variation (CV)",
        "CV is the standard deviation divided by the mean, expressed as a "
        "percentage. It measures how consistent something is relative to its "
        "size. A person who sleeps 8 hours with an SD of 1 hour has "
        "CV = 12.5%. A person who sleeps 6 hours with the same SD of 1 hour "
        "has CV = 16.7%, so they are relatively less consistent.",
        "I used CV to compare sleep consistency between participants in a "
        "fair way. Without CV, a person who sleeps less would automatically "
        "look more variable even if they were equally consistent.",
        "Sleep consistency analysis, classifying consistent vs. variable sleepers.")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 2: Comparing Groups
    # ═══════════════════════════════════════════════════════════════
    add_heading(doc, "2. Comparing Groups", level=1)
    add_body(doc,
        "The core of my project was comparing groups (like good sleepers "
        "vs. short sleepers) to see if they are actually different.",
        italic=True, size=10)

    add_tool(doc,
        "Welch's Independent Two-Sample t-Test",
        "A test that compares the averages of two separate groups and tells "
        "you whether the difference is likely real or just random chance. "
        "\"Welch's\" means it doesn't assume the two groups have the same "
        "amount of spread (variance), which is safer when groups are "
        "different sizes.",
        "This was my main hypothesis-testing tool. For each hypothesis, I "
        "split people into two groups and asked: is the average different "
        "enough to not be random? For example, do people who sleep 7+ hours "
        "have a lower resting heart rate than people who sleep under 6?",
        "All three main hypotheses, sleep consistency groups, sedentary groups.")

    add_tool(doc,
        "Paired t-Test",
        "Like a regular t-test, but for comparing the same people under two "
        "different conditions. Instead of comparing Group A vs. Group B, "
        "you compare each person to themselves.",
        "In my recovery analysis, I wanted to know if the SAME person "
        "sleeps differently after a high-activity day versus a low-activity "
        "day. A paired test is more powerful here because it removes all "
        "the differences between people and focuses on within-person changes.",
        "Recovery analysis: same person's sleep after active vs. rest days.")

    add_tool(doc,
        "One-Way ANOVA",
        "ANOVA stands for Analysis of Variance. It tests whether three or "
        "more groups have different averages. A t-test can only compare two "
        "groups at a time, but ANOVA can compare many groups at once.",
        "I used ANOVA when I had more than two groups to compare. For the "
        "day-of-week analysis, I needed to compare sleep across all seven "
        "days. Running seven separate t-tests would inflate my chances of "
        "a false positive, so ANOVA is the right tool.",
        "Day-of-week profile (7 days), dose-response quartile analysis (4 groups).")

    add_tool(doc,
        "P-Value",
        "The probability of seeing a result this extreme (or more extreme) "
        "if there were actually no real difference. A small p-value (like "
        "0.003) means it would be very unlikely to get this result by "
        "random chance alone, so the difference is probably real. A large "
        "p-value (like 0.66) means the result could easily happen by chance.",
        "I set my significance level at 0.05 before running any tests. "
        "This means I would only call a result \"significant\" if there was "
        "less than a 5% chance it was due to randomness. Only Hypothesis 3 "
        "(weekend sleep, p = 0.003) met this threshold.",
        "Every hypothesis test in the project.")

    add_tool(doc,
        "Cohen's d (Effect Size)",
        "A number that tells you how big the difference between two groups "
        "is, measured in standard deviations. Less than 0.2 is negligible, "
        "0.2 to 0.5 is small, 0.5 to 0.8 is medium, and above 0.8 is large.",
        "P-values have a problem: with a big enough sample, even a tiny "
        "meaningless difference can become \"statistically significant.\" "
        "Cohen's d fixes this by telling you HOW BIG the difference is, "
        "not just whether it exists. For Hypothesis 1, d = 0.10 told me the "
        "difference was negligible even if I had thousands of people.",
        "All three hypotheses, all group comparisons throughout the project.")

    add_tool(doc,
        "Significance Level (Alpha = 0.05)",
        "The cutoff I chose for deciding whether a result counts as "
        "\"statistically significant.\" Setting alpha at 0.05 means I accept "
        "a 5% risk of saying a difference is real when it actually isn't "
        "(a false positive).",
        "I set this BEFORE running any tests, which is important because "
        "picking your cutoff after seeing the results would be cheating. "
        "Scientists call this \"a priori\" significance testing.",
        "Applied to every hypothesis test in the project.")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 3: Measuring Relationships
    # ═══════════════════════════════════════════════════════════════
    add_heading(doc, "3. Measuring Relationships", level=1)
    add_body(doc,
        "Sometimes I needed to measure how two variables move together, "
        "not just compare group averages.",
        italic=True, size=10)

    add_tool(doc,
        "Pearson Correlation (r)",
        "A number between -1 and +1 that measures how closely two variables "
        "move together. r = +1 means they go up together perfectly. "
        "r = -1 means one goes up while the other goes down. r = 0 means "
        "no relationship at all.",
        "I used correlation to measure how strongly different health "
        "variables are related to each other. For example, is there a "
        "relationship between how many steps someone takes and how long "
        "they sleep?",
        "Correlation matrix (all variable pairs), individual-level patterns, "
        "recovery analysis, sedentary behavior analysis.")

    add_tool(doc,
        "Correlation Matrix and Heatmap",
        "A table that shows the Pearson correlation between every pair of "
        "variables at once. A heatmap colors the cells so you can quickly "
        "spot strong relationships (dark blue or dark red) versus weak ones "
        "(white).",
        "With many variables (sleep, steps, active minutes, sedentary time, "
        "calories, heart rate), I needed a way to see all the relationships "
        "at once instead of checking them one by one.",
        "Correlation analysis: heatmap of all health variables.")

    add_tool(doc,
        "Linear Regression",
        "Draws the best-fit straight line through a scatter plot. The line "
        "has a slope (how steep it is) and an R-squared value (how well "
        "the line fits the data). R-squared ranges from 0 (terrible fit) "
        "to 1 (perfect fit).",
        "I used regression as a \"dose-response\" check. Instead of just "
        "splitting people into two groups (like \"good sleep\" vs. \"short "
        "sleep\"), regression uses the actual continuous numbers. This way "
        "my conclusions don't depend on where I drew the group cutoff lines.",
        "Sleep vs. RHR regression, dose-response analyses for all three hypotheses.")

    add_tool(doc,
        "Partial Correlation",
        "A correlation between two variables after mathematically removing "
        "the influence of a third variable. It answers: \"Is the "
        "relationship between A and B still there after I account for C?\"",
        "For Hypothesis 1, I was worried that physical activity might be "
        "the real reason some people had lower heart rates, not sleep. "
        "I used partial correlation to check the sleep-heart rate "
        "relationship while controlling for activity level. The "
        "relationship stayed non-significant, which told me activity "
        "was not secretly driving the result.",
        "Hypothesis 1 confounding check: sleep vs. RHR, controlling for "
        "very active minutes.")

    add_tool(doc,
        "R-Squared (Coefficient of Determination)",
        "The percentage of variation in one variable that is explained by "
        "another. If R-squared = 0.25, that means 25% of the variation in "
        "sleep can be explained by activity level. The other 75% comes from "
        "other factors.",
        "I reported R-squared alongside my regression results so readers "
        "could see not just whether a relationship exists, but how much "
        "it actually explains.",
        "Regression analyses for all three hypotheses.")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 4: Handling Tricky Situations
    # ═══════════════════════════════════════════════════════════════
    add_heading(doc, "4. Handling Tricky Situations", level=1)
    add_body(doc,
        "Real data is messy. These tools helped me deal with problems "
        "like confounding variables, arbitrary group cutoffs, and "
        "misleading averages.",
        italic=True, size=10)

    add_tool(doc,
        "Confounding Variable Control",
        "A confounding variable is something that affects both the thing "
        "you're studying and the outcome, which can trick you into "
        "thinking there's a relationship when there isn't (or hiding "
        "one that exists). Controlling for it means mathematically "
        "removing its influence.",
        "Physical activity could affect both sleep and heart rate. If "
        "active people sleep more AND have lower heart rates, I might "
        "wrongly conclude that sleep lowers heart rate when really "
        "exercise is doing both. I used partial correlation to check this.",
        "Hypothesis 1: controlling for activity when testing sleep vs. heart rate.")

    add_tool(doc,
        "Dose-Response Analysis",
        "Instead of splitting people into just two groups, you look at "
        "the full range of values to see if more of something leads to "
        "more (or less) of something else. Like checking whether 5 hours, "
        "6 hours, 7 hours, and 8 hours of sleep each produce a "
        "different heart rate.",
        "A common criticism of group comparisons is that the cutoff "
        "point is arbitrary. Why split at 7 hours and not 6.5? Dose-response "
        "analysis avoids this by using the full continuous data. If the "
        "group comparison and the dose-response analysis agree, the "
        "finding is more trustworthy.",
        "All three hypotheses: regression on continuous data alongside "
        "group comparisons. Recovery analysis: quartile-based dose-response.")

    add_tool(doc,
        "Reverse Causation Check",
        "Testing whether the cause and effect might be backwards. If "
        "active people sleep more, is it because activity helps sleep, "
        "or because sleeping well gives people more energy to be active?",
        "In my recovery analysis, I tested both directions: does "
        "today's activity predict tonight's sleep, AND does last "
        "night's sleep predict today's activity? This helps figure out "
        "which direction the relationship goes (or if it goes both ways).",
        "Recovery analysis: activity to sleep AND sleep to next-day activity.")

    add_tool(doc,
        "Median Split Grouping",
        "Dividing participants into two groups by finding the middle "
        "value (median) and putting everyone below it in one group and "
        "everyone above it in the other.",
        "I needed a fair way to create groups for variables that don't "
        "have natural cutoff points. For sedentary time, there's no "
        "official guideline like the WHO 150-minute rule for exercise. "
        "The median split creates two equal-sized groups.",
        "Sedentary behavior (high vs. low sedentary), sleep consistency "
        "(consistent vs. variable sleepers).")

    # ═══════════════════════════════════════════════════════════════
    # SECTION 5: Advanced Techniques
    # ═══════════════════════════════════════════════════════════════
    add_heading(doc, "5. Advanced Techniques", level=1)
    add_body(doc,
        "These techniques go beyond basic hypothesis testing. They helped "
        "me find deeper patterns and avoid being misled by averages.",
        italic=True, size=10)

    add_tool(doc,
        "Simpson's Paradox Analysis",
        "A situation where a trend that appears in the overall group "
        "disappears or reverses when you look at individuals separately. "
        "The group average can literally lie about what's happening to "
        "each person.",
        "When I looked at all 35 people together, there was almost no "
        "correlation between steps and sleep. But when I looked at each "
        "person individually, some had a positive relationship and others "
        "had a negative one. The average of opposite effects is close to "
        "zero, which hides the real patterns. This is why one-size-fits-all "
        "health advice can be misleading.",
        "Individual patterns analysis: pooled vs. between-person vs. "
        "within-person correlations.")

    add_tool(doc,
        "Within-Person vs. Between-Person Analysis",
        "Between-person analysis compares different people to each other "
        "(\"Do active people sleep more than inactive people?\"). "
        "Within-person analysis compares the same person to themselves "
        "(\"Does THIS person sleep more on days when THEY are more active?\"). "
        "These can give opposite answers.",
        "Between-person averages can be misleading because people differ "
        "in so many ways (age, health, lifestyle). Within-person analysis "
        "controls for all of that automatically, because each person is "
        "their own comparison. I used both approaches and compared them.",
        "Recovery analysis (paired t-test), individual patterns "
        "(per-person correlations vs. group correlation).")

    add_tool(doc,
        "Quadrant Analysis",
        "Plotting two variables on a scatter plot and dividing it into "
        "four sections (quadrants) based on the median of each variable. "
        "This creates four groups: high-high, high-low, low-high, low-low.",
        "I used this to look for \"active couch potatoes,\" people who "
        "are both very active AND very sedentary in the same day. "
        "You might think being active and being sedentary are opposites, "
        "but some people exercise for an hour and then sit for the rest "
        "of the day.",
        "Sedentary behavior analysis: activity minutes vs. sedentary "
        "minutes quadrant plot.")

    add_tool(doc,
        "Quartile Binning (Dose-Response Groups)",
        "Dividing the data into four equal-sized groups based on a "
        "variable (lowest 25%, next 25%, next 25%, highest 25%), then "
        "comparing the outcome across those four groups.",
        "This is a way to see if the relationship between two variables "
        "follows a step-by-step pattern. If sleep increases smoothly from "
        "the least active quartile to the most active quartile, that "
        "suggests a dose-response relationship. If it's flat or random, "
        "there probably isn't one.",
        "Recovery analysis: activity quartiles vs. sleep duration.")

    add_tool(doc,
        "Spaghetti Plots",
        "A line chart where each person gets their own line showing how "
        "their values change over time. It looks like a pile of spaghetti "
        "noodles because everyone's line goes in a different direction.",
        "I wanted to show how different each person's sleep and activity "
        "patterns are. A single average line hides all this variation. "
        "Spaghetti plots make it visually obvious that people are very "
        "different from each other, which supports my conclusion that "
        "personalized health advice is needed.",
        "Individual patterns analysis: sleep over time and steps over time "
        "for each participant.")

    # ═══════════════════════════════════════════════════════════════
    # Summary Table
    # ═══════════════════════════════════════════════════════════════
    doc.add_page_break()
    add_heading(doc, "Quick Reference Table", level=1)

    table = doc.add_table(rows=1, cols=3)
    table.style = "Light Shading Accent 1"
    hdr = table.rows[0]
    hdr.cells[0].text = "Tool"
    hdr.cells[1].text = "What It Tells You"
    hdr.cells[2].text = "When I Used It"

    rows = [
        ("Mean", "The average value", "Every analysis"),
        ("Standard Deviation", "How spread out the data is", "Every analysis"),
        ("Standard Error", "How precise the average is", "Confidence intervals"),
        ("95% Confidence Interval", "Range where the true value probably falls", "Error bars on charts"),
        ("Coefficient of Variation", "Consistency relative to the average", "Sleep consistency"),
        ("Welch's t-Test", "Are two group averages really different?", "All 3 main hypotheses"),
        ("Paired t-Test", "Same person, two conditions: different?", "Recovery analysis"),
        ("ANOVA", "Are 3+ group averages different?", "Day-of-week, quartiles"),
        ("P-Value", "Could this result be random chance?", "Every hypothesis test"),
        ("Cohen's d", "How big is the difference?", "Every group comparison"),
        ("Alpha = 0.05", "My pre-set cutoff for significance", "All tests"),
        ("Pearson Correlation (r)", "Do two variables move together?", "Correlation matrix"),
        ("Linear Regression", "Best-fit line, slope, R-squared", "Dose-response checks"),
        ("Partial Correlation", "Relationship after removing a third variable", "Confounding check"),
        ("R-Squared", "How much variation is explained?", "Regression results"),
        ("Dose-Response Analysis", "Does more of X give more of Y?", "All 3 hypotheses"),
        ("Reverse Causation Check", "Which direction does the effect go?", "Recovery analysis"),
        ("Median Split", "Create two equal groups from continuous data", "Sedentary, consistency"),
        ("Simpson's Paradox", "Group trend hides opposite individual trends", "Individual patterns"),
        ("Within-Person Analysis", "Compare each person to themselves", "Recovery, individuals"),
        ("Quadrant Analysis", "Sort into 4 groups by two variables", "\"Active couch potato\""),
        ("Quartile Binning", "Divide into 4 equal groups", "Recovery dose-response"),
        ("Spaghetti Plots", "Show each person's individual trajectory", "Individual patterns"),
    ]

    for tool, what, when in rows:
        row = table.add_row()
        row.cells[0].text = tool
        row.cells[1].text = what
        row.cells[2].text = when

    # Set font size for table
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(9)
                    run.font.name = "Calibri"

    doc.save(str(OUTPUT))
    print(f"Created: {OUTPUT}")


if __name__ == "__main__":
    build()
