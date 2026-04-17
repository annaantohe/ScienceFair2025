"""
Build the CSEF written report (.docx).

Generates a complete written report with new title, expanded analyses,
literature review, and reframed narrative. Embeds figures from the
analysis notebooks.

Usage:
    python build_report.py

Output:
    CSEF_2026_Report.docx  (in this directory)
"""

from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from PIL import Image

# ── Paths ────────────────────────────────────────────────────────────────
BASE = Path(__file__).parent

# Figure directories
ENHANCED = BASE / "enhanced_stats"
CORR = BASE / "correlation"
CONSIST = BASE / "sleep_consistency"
SEDENTARY = BASE / "sedentary"
DOW = BASE / "day_of_week"
RECOVERY = BASE / "recovery"
INDIVIDUAL = BASE / "individual"

OUTPUT = BASE / "CSEF_2026_Report.docx"

# ── Helpers ──────────────────────────────────────────────────────────────

def add_heading(doc, text, level=1):
    """Add a heading."""
    return doc.add_heading(text, level=level)


def add_text(doc, text, bold=False, italic=False, font_size=12):
    """Add a paragraph of body text."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(font_size)
    run.font.name = "Calibri"
    run.bold = bold
    run.italic = italic
    return p


def add_figure(doc, image_path, caption, width=Inches(5.5)):
    """Add a centered figure with caption."""
    # Image paragraph
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()

    # Scale to fit while respecting aspect ratio
    img = Image.open(image_path)
    w, h = img.size
    aspect = h / w
    final_width = width
    final_height = int(width * aspect)
    # Cap height at 4 inches
    if final_height > Inches(4):
        final_height = Inches(4)
        final_width = int(final_height / aspect)

    run.add_picture(str(image_path), width=final_width)

    # Caption
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap.add_run(caption)
    run.font.size = Pt(10)
    run.font.name = "Calibri"
    run.italic = True
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    return p


def add_wide_figure(doc, image_path, caption, width=Inches(6.5)):
    """Add a wider figure for panoramic charts."""
    return add_figure(doc, image_path, caption, width=width)


# ── Document sections ────────────────────────────────────────────────────

def build_title_page(doc):
    """Create the title page."""
    # Spacing before title
    for _ in range(4):
        doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(
        "Do Popular Health Assumptions Survive Real Data?\n"
        "Testing Sleep, Activity, and Heart Rate Relationships\n"
        "with Fitbit Wearables"
    )
    run.font.size = Pt(22)
    run.font.name = "Calibri"
    run.bold = True

    doc.add_paragraph()

    for text in [
        "Anna Antohe",
        "8th Grade",
        "Challenge School",
        "",
        "Junior Medicine & Health Sciences",
        "2025\u20132026 Science Fair Season",
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.size = Pt(14)
        run.font.name = "Calibri"

    doc.add_page_break()


def build_abstract(doc):
    """Abstract section."""
    add_heading(doc, "Abstract")

    abstract = (
        "Fitness trackers are worn by millions of people who receive health "
        "recommendations based on assumed relationships between physical activity, "
        "sleep, and heart rate. This project tested three such assumptions using real "
        "Fitbit data from 35 adults collected over two months."
        "\n\n"
        "Hypothesis 1: Nights with seven or more hours of sleep produce a lower "
        "next-day resting heart rate than nights with fewer than six hours. Result: "
        "Not supported (p = 0.66, Cohen\u2019s d = 0.10). Average resting heart rates were "
        "nearly identical across sleep groups."
        "\n\n"
        "Hypothesis 2: Participants meeting the WHO guideline of 150 minutes of "
        "vigorous activity per week sleep longer than those who do not. Result: Not "
        "supported (p = 0.18, Cohen\u2019s d = 0.27). The less-active group actually slept "
        "slightly more."
        "\n\n"
        "Hypothesis 3: People sleep longer on weekends than on weekdays. "
        "Result: Supported (p = 0.003, Cohen\u2019s d = 0.23). Participants slept 54 "
        "minutes more on weekends, consistent with the \u201csocial jet lag\u201d phenomenon "
        "described in chronobiology research."
        "\n\n"
        "Extended analyses revealed that sleep consistency varied enormously between "
        "individuals, that activity\u2013sleep relationships reversed direction across "
        "people (Simpson\u2019s Paradox), and that day-to-day within-person patterns "
        "differed from group-level trends."
        "\n\n"
        "These findings align with published meta-analyses showing that the "
        "exercise\u2013sleep effect is small and often non-significant. The results suggest "
        "that common health assumptions embedded in wearable technology recommendations "
        "may not be reliably supported by the consumer-grade data these devices "
        "collect, highlighting the need for personalized rather than one-size-fits-all "
        "health guidance."
    )
    add_text(doc, abstract)
    doc.add_page_break()


def build_introduction(doc):
    """Introduction with literature review integration."""
    add_heading(doc, "Introduction")

    # Hook
    add_text(doc,
        "Millions of people wear fitness trackers. Health apps tell them "
        "\u201cexercise more to sleep better\u201d and \u201cget enough sleep to keep "
        "your heart rate healthy.\u201d These sound like common sense. But are they "
        "actually true?"
    )

    add_text(doc,
        "I tested three popular health assumptions using real Fitbit data from "
        "35 adults over two months. I chose this topic because health and medicine "
        "have been important to me for a long time, and I wanted to work with real "
        "data and statistics to study health in a measurable way. What I found "
        "surprised me: only one of my three hypotheses was supported by the data. "
        "The other two \u2014 the ones that seem most \u201cobvious\u201d \u2014 collapsed "
        "when tested against real measurements."
    )

    # Wearable technology context
    add_heading(doc, "Wearable Technology in Health Research", level=2)

    add_text(doc,
        "Wearable fitness trackers are sensor-based devices that continuously record "
        "data related to movement and health during everyday life. Many devices like "
        "Fitbits and Apple Watches track step counts, minutes spent at different "
        "activity intensities, sleep duration, and heart rate. Research has shown these "
        "devices can be valuable tools for health science."
    )

    add_text(doc,
        "For example, the National Institutes of Health conducted a study finding that "
        "artificial intelligence may be able to predict hospitalization risk from "
        "wearable fitness tracker data, with their best model correctly predicting "
        "hospitalizations 91% of the time (Dhingra et al., 2025). The Apple Heart "
        "Study, with over 400,000 participants, showed that smartwatch alerts for "
        "irregular pulse had a positive predictive value of 0.84 for atrial "
        "fibrillation (Perez et al., 2019). These studies demonstrate that wearable "
        "data contains real health signals \u2014 but they also used much larger "
        "samples and more sophisticated methods than a typical consumer would have "
        "access to."
    )

    # Exercise-sleep literature
    add_heading(doc, "The Exercise\u2013Sleep Connection: Weaker Than Expected", level=2)

    add_text(doc,
        "Before starting my analysis, I assumed the relationship between exercise and "
        "sleep would be strong and obvious. The published research tells a different "
        "story. Kredlow et al. (2015) conducted a meta-analysis of 66 studies and "
        "found that exercise has only small effects on total sleep time and sleep "
        "efficiency, and small-to-medium effects on how quickly you fall asleep. "
        "Exercise intensity did not significantly change the results. This was "
        "eye-opening \u2014 the effect exists but it is much smaller than popular "
        "health advice implies."
    )

    add_text(doc,
        "Even more strikingly, Zhao et al. (2023) analyzed 11 randomized controlled "
        "trials with 3,599 participants and found that the overall effect of physical "
        "activity on sleep was not statistically significant (d = 0.02, p = 0.15). "
        "High-intensity activity showed no significant sleep effect. Falck et al. "
        "(2021) described the \u201cathlete\u2019s sleep paradox\u201d: athletes who far "
        "exceed 150 minutes of activity per week often have worse sleep than the "
        "general population, suggesting the dose-response curve may be an inverted-U."
    )

    # Sleep regularity
    add_heading(doc, "Sleep Regularity: A Cutting-Edge Angle", level=2)

    add_text(doc,
        "Recent research has shifted focus from how much people sleep to how "
        "consistently they sleep. Phillips et al. (2017) introduced the Sleep "
        "Regularity Index and studied 61 college students for 30 days using wrist-worn "
        "trackers similar to Fitbits. Irregular sleepers had worse academic performance "
        "(r = 0.37, p < 0.004) and shifted circadian rhythms, independent of total "
        "sleep duration."
    )

    add_text(doc,
        "Windred et al. (2024), in a massive study of approximately 60,000 adults from "
        "the UK Biobank, found that sleep regularity is a stronger predictor of "
        "mortality risk than sleep duration. The most regular sleepers had 20\u201348% "
        "lower all-cause mortality risk. Huang et al. (2020) found that among 1,992 "
        "adults, those with the most irregular sleep had more than double the "
        "cardiovascular event risk. These findings motivated me to look beyond group "
        "averages and examine sleep consistency in my own data."
    )

    # Social jet lag
    add_heading(doc, "Social Jet Lag and Weekend Sleep", level=2)

    add_text(doc,
        "Wittmann et al. (2006) coined the term \u201csocial jet lag\u201d to describe "
        "the mismatch between our biological clocks and socially imposed schedules "
        "(work, school). They found that \u201cnight owls\u201d had the biggest "
        "weekday-weekend sleep gaps because they are forced to wake up early on "
        "workdays but can sleep in on weekends. \u00c5kerstedt et al. (2019), in a "
        "cohort of 43,880 people followed for 13 years, found that short sleepers who "
        "compensated with longer weekend sleep showed no increased mortality compared "
        "to consistent 7-hour sleepers \u2014 but consistently short sleepers had 65% "
        "higher mortality. This suggests weekend catch-up sleep may actually protect "
        "you, but the fact that you need it signals chronic sleep debt."
    )

    # Wearable accuracy
    add_heading(doc, "Fitbit Accuracy and Data Source", level=2)

    add_text(doc,
        "It is important to be honest about what Fitbit devices can and cannot measure. "
        "Haghayegh et al. (2019) reviewed Fitbit accuracy compared to polysomnography "
        "(the gold-standard sleep test) and found that early Fitbit models "
        "overestimated total sleep time by 7\u201367 minutes. Sensitivity for detecting "
        "sleep was good (0.95\u20130.96) but specificity for detecting wakefulness was "
        "lower (0.58\u20130.69). This means Fitbits are good at knowing when you are "
        "asleep but less reliable at catching brief awakenings."
    )

    add_text(doc,
        "My dataset comes from a pilot study by Brinton et al. (2017), where 30\u201335 "
        "participants were recruited through Amazon Mechanical Turk and connected their "
        "personal Fitbit devices to a data collection platform called Fitabase. Data "
        "was collected March\u2013May 2016. The resulting de-identified dataset was "
        "published on Zenodo and later uploaded to Kaggle, which is where I found it."
    )

    # Research questions
    add_heading(doc, "Research Questions and Hypotheses", level=2)

    add_text(doc,
        "Based on my background research, I formulated three testable hypotheses "
        "that challenge common health assumptions embedded in wearable technology "
        "recommendations:"
    )

    add_text(doc,
        "Hypothesis 1: Nights with seven or more hours of sleep produce a lower "
        "next-day resting heart rate than nights with fewer than six hours.",
        bold=True
    )

    add_text(doc,
        "Hypothesis 2: Participants meeting the WHO guideline of 150 minutes of "
        "vigorous activity per week sleep longer than those who do not.",
        bold=True
    )

    add_text(doc,
        "Hypothesis 3: People sleep longer on weekends than on weekdays.",
        bold=True
    )

    add_text(doc,
        "I chose these because they represent exactly the kind of assumptions health "
        "apps make when giving recommendations to millions of users. If these "
        "assumptions do not hold in real wearable data, it raises important questions "
        "about the advice these apps provide."
    )

    doc.add_page_break()


def build_methods(doc):
    """Materials and methods section."""
    add_heading(doc, "Materials and Methods")

    add_heading(doc, "Materials", level=2)
    materials = [
        "Computer with internet access (to download the dataset and run analysis)",
        "Kaggle Fitbit dataset (Fitabase data, CSV files downloaded from Kaggle)",
        "JupyterLab / Jupyter Notebooks (for running code and creating graphs)",
        "Python 3 with libraries: pandas (data manipulation), numpy (numerical "
        "computing), matplotlib and seaborn (visualization), scipy (statistical tests)",
        "GitHub repository for version control and reproducibility",
    ]
    for m in materials:
        p = doc.add_paragraph(m, style="List Bullet")

    add_heading(doc, "Dataset Description", level=2)
    add_text(doc,
        "The dataset contains continuous Fitbit tracking data from 35 adults collected "
        "over two periods: March 12 \u2013 April 11, 2016 and April 12 \u2013 May 12, 2016. "
        "Key data files include daily activity summaries (steps, active minutes at "
        "various intensities, sedentary minutes, calories), minute-level sleep records "
        "(sleep value at each minute), and second-level heart rate measurements."
    )

    add_text(doc,
        "Data availability varied across participants. Of the 35 users with activity "
        "data, 24 had sleep data, 15 had heart rate data, and only 12 had complete "
        "overlap across all three domains. This uneven coverage is an important "
        "limitation that affects statistical power, particularly for Hypothesis 1 "
        "which requires both sleep and heart rate data."
    )

    add_heading(doc, "Data Preparation", level=2)
    add_text(doc,
        "I loaded the CSV files into Python using pandas and combined data across the "
        "two collection periods. For each participant-day, I calculated total sleep "
        "duration (from minute-level sleep records), very active minutes (from daily "
        "activity summaries), total steps, sedentary minutes, and an estimated resting "
        "heart rate. Resting heart rate was approximated using the 15th percentile of "
        "each person\u2019s daily heart rate readings, since Fitbit did not directly "
        "report resting heart rate in the 2016 data format."
    )

    add_text(doc,
        "Data cleaning included removing days with zero or clearly erroneous values, "
        "matching sleep records to the correct calendar date (since sleep spans "
        "midnight), and verifying that participant IDs aligned across data files."
    )

    add_heading(doc, "Statistical Methods", level=2)
    add_text(doc,
        "For each hypothesis, I used independent-samples t-tests to compare group "
        "means. Beyond simple p-values, I calculated Cohen\u2019s d effect sizes to "
        "measure the magnitude of differences (using thresholds of 0.2 = small, "
        "0.5 = medium, 0.8 = large), and 95% confidence intervals to show the "
        "precision of estimates."
    )

    add_text(doc,
        "For dose-response analysis, I used ordinary least-squares regression to test "
        "whether continuous relationships existed (reporting R\u00b2). For the "
        "correlation analysis, I computed Pearson correlation coefficients across all "
        "variable pairs with significance testing. For day-of-week comparisons, I used "
        "one-way ANOVA. For the recovery analysis, I used a within-person design "
        "comparing each participant\u2019s high-activity days to their low-activity days."
    )

    add_text(doc,
        "I also checked for confounding in Hypothesis 1 by testing whether same-day "
        "activity level explained the sleep\u2013heart rate relationship using partial "
        "correlation."
    )

    add_heading(doc, "Extended Analyses", level=2)
    add_text(doc,
        "Beyond the three original hypotheses, I conducted six additional analyses "
        "to explore the data more deeply: (1) a full variable correlation matrix, "
        "(2) sleep consistency analysis using per-person standard deviation and "
        "coefficient of variation, (3) sedentary behavior deep-dive including "
        "\u201cactive couch potato\u201d classification, (4) day-of-week profiles for "
        "all seven days, (5) within-person recovery analysis testing whether "
        "high-activity days are followed by longer sleep, and (6) individual-level "
        "pattern analysis including Simpson\u2019s Paradox checks."
    )

    doc.add_page_break()


def build_results_hypotheses(doc):
    """Results section - original three hypotheses."""
    add_heading(doc, "Results")

    add_text(doc,
        "This project used an existing Fitbit dataset, so all results are based on "
        "patterns in recorded sleep, heart rate, and activity data. The results below "
        "present both the original hypothesis tests and the extended analyses, with "
        "effect sizes and confidence intervals alongside p-values."
    )

    # ── H1 ───────────────────────────────────────────────────────────────
    add_heading(doc, "Hypothesis 1: Sleep Duration and Next-Day Resting Heart Rate",
                level=2)

    add_text(doc,
        "This analysis compared nightly sleep duration to the next-day approximated "
        "resting heart rate (RHR). Nights were grouped into three sleep categories: "
        "less than 6 hours, 6\u20137 hours, and 7 or more hours."
    )

    add_figure(doc, ENHANCED / "H1_Enhanced_Groups.png",
               "Figure 1: Comparison of next-day resting heart rate across three "
               "sleep duration groups, with 95% confidence intervals and effect sizes.")

    add_text(doc,
        "Average resting heart rates were nearly identical across sleep groups. A "
        "two-sample t-test comparing nights with less than 6 hours of sleep to nights "
        "with 7 or more hours produced a p-value of 0.66 with a Cohen\u2019s d of 0.10 "
        "(negligible effect size). The 95% confidence intervals for all groups "
        "overlapped extensively."
    )

    add_figure(doc, ENHANCED / "H1_Dose_Response.png",
               "Figure 2: Dose-response analysis \u2014 continuous relationship between "
               "sleep hours and next-day RHR. R\u00b2 = 0.0001.")

    add_text(doc,
        "The dose-response regression confirmed that sleep duration explained "
        "virtually none of the variation in resting heart rate (R\u00b2 = 0.0001). "
        "I also checked whether same-day physical activity was confounding this "
        "relationship; it was not. This hypothesis was not supported."
    )

    # ── H2 ───────────────────────────────────────────────────────────────
    add_heading(doc, "Hypothesis 2: Physical Activity and Sleep Duration", level=2)

    add_text(doc,
        "This analysis compared average sleep duration between participants meeting "
        "the WHO guideline of 150 minutes of vigorous activity per week and those "
        "who did not."
    )

    add_wide_figure(doc, ENHANCED / "H2_Enhanced.png",
                    "Figure 3: Activity group comparison (left) and dose-response "
                    "regression (right) for weekly very active minutes vs. sleep hours.")

    add_text(doc,
        "The more-active group (those meeting the 150-minute threshold) actually "
        "slept slightly less than the less-active group, though this difference "
        "was not statistically significant (p = 0.18, Cohen\u2019s d = 0.27, small "
        "effect size). The continuous regression showed a near-flat relationship. "
        "This result is consistent with Zhao et al. (2023), who found the overall "
        "effect of physical activity on sleep was not significant across 11 "
        "randomized trials. This hypothesis was not supported."
    )

    # ── H3 ───────────────────────────────────────────────────────────────
    add_heading(doc, "Hypothesis 3: Weekend vs. Weekday Sleep Patterns", level=2)

    add_text(doc,
        "This analysis compared average sleep hours and very active minutes between "
        "weekdays and weekends."
    )

    add_wide_figure(doc, ENHANCED / "H3_Enhanced.png",
                    "Figure 4: Weekend vs. weekday comparison for sleep duration "
                    "(left) and very active minutes (right), with 95% CIs.")

    add_text(doc,
        "Participants slept approximately 54 minutes more on weekends than on "
        "weekdays (p = 0.003, Cohen\u2019s d = 0.23, small-to-medium effect). This "
        "was the strongest and clearest finding in the entire project. Meanwhile, "
        "very active minutes showed no significant weekday-weekend difference "
        "(p = 0.81), suggesting that the sleep increase is driven by schedule "
        "flexibility rather than changes in physical activity."
    )

    add_text(doc,
        "This finding is consistent with the \u201csocial jet lag\u201d phenomenon "
        "described by Wittmann et al. (2006). The weekday-weekend gap I measured "
        "is not just \u201cpeople being lazy on weekends\u201d \u2014 it reflects a real "
        "mismatch between biology and society that has documented health consequences. "
        "\u00c5kerstedt et al. (2019) found that weekend sleep recovery may protect "
        "against mortality, but the need to recover signals chronic weekday sleep debt. "
        "This hypothesis was supported."
    )

    doc.add_page_break()


def build_results_extended(doc):
    """Results section - extended analyses."""
    add_heading(doc, "Extended Analyses", level=1)

    add_text(doc,
        "To go beyond the three original hypotheses, I conducted additional analyses "
        "that revealed deeper patterns in the data. These extended analyses were "
        "motivated by the published literature and by the observation that group "
        "averages may hide important individual-level variation."
    )

    # ── Correlation ──────────────────────────────────────────────────────
    add_heading(doc, "Correlation Analysis", level=2)

    add_text(doc,
        "I computed Pearson correlations between all pairs of numeric variables "
        "(sleep hours, very active minutes, fairly active minutes, lightly active "
        "minutes, sedentary minutes, total steps, calories, and resting heart rate) "
        "to get a complete picture of how these measures relate to each other."
    )

    add_figure(doc, CORR / "Correlation_Heatmap.png",
               "Figure 5: Full variable correlation heatmap with significance markers. "
               "Red = positive correlation, blue = negative.")

    add_text(doc,
        "The heatmap reveals that activity variables (steps, active minutes, calories) "
        "cluster tightly together, confirming they measure the same underlying "
        "behavior. However, sleep duration shows near-zero correlations with all "
        "activity variables. This visually explains why Hypotheses 1 and 2 were not "
        "significant: sleep and activity are largely independent in this dataset."
    )

    add_figure(doc, CORR / "Sleep_Correlations_Bar.png",
               "Figure 6: How each variable correlates with sleep hours.")

    # ── Sleep Consistency ────────────────────────────────────────────────
    add_heading(doc, "Sleep Consistency Analysis", level=2)

    add_text(doc,
        "Motivated by Phillips et al. (2017) and Windred et al. (2024), I examined "
        "not just how much people sleep on average, but how consistently they sleep "
        "from night to night. For each participant with at least 7 nights of data, "
        "I calculated the standard deviation and coefficient of variation of their "
        "nightly sleep duration."
    )

    add_wide_figure(doc, CONSIST / "Sleep_Consistency_Distribution.png",
                    "Figure 7: Distribution of per-person sleep variability (SD) and "
                    "its relationship to average sleep duration.")

    add_text(doc,
        "Sleep regularity varied enormously between individuals. Some participants "
        "varied by less than 30 minutes night-to-night, while others varied by over "
        "2 hours. I classified participants as \u201cconsistent sleepers\u201d (below-median "
        "SD) and \u201cvariable sleepers\u201d (above-median SD) and compared them on "
        "activity and health measures."
    )

    add_wide_figure(doc, CONSIST / "Sleep_Consistency_Comparison.png",
                    "Figure 8: Comparison of consistent vs. variable sleepers on "
                    "steps, active minutes, sedentary time, and resting heart rate.")

    add_text(doc,
        "This analysis connects to cutting-edge research showing that sleep regularity "
        "is a stronger predictor of mortality risk than sleep duration (Windred et al., "
        "2024). Even though my sample was too small to detect significant differences "
        "between consistent and variable sleepers, the enormous individual variation "
        "in regularity is itself an important observation."
    )

    # ── Day of Week ──────────────────────────────────────────────────────
    add_heading(doc, "Day-of-Week Profiles", level=2)

    add_text(doc,
        "To expand the binary weekday/weekend comparison from Hypothesis 3, I "
        "analyzed sleep and activity patterns across all seven days of the week."
    )

    add_figure(doc, DOW / "Weekly_Combined_Profile.png",
               "Figure 9: Combined 7-day profile showing sleep duration and step "
               "count for each day of the week.")

    add_text(doc,
        "The full weekly profile reveals that the weekend sleep increase is primarily "
        "driven by Saturday and Sunday nights, with a characteristic dip on Monday as "
        "people return to work and school schedules. Activity levels remain relatively "
        "consistent across all days. ANOVA confirmed that day of the week significantly "
        "affects sleep duration."
    )

    add_wide_figure(doc, DOW / "Weekly_Sleep_Profile.png",
                    "Figure 10: Sleep duration by day of week with standard error bars.")

    # ── Sedentary ────────────────────────────────────────────────────────
    add_heading(doc, "Sedentary Behavior Analysis", level=2)

    add_text(doc,
        "The dataset includes sedentary minutes, which I had not used in the original "
        "hypotheses. Excessive sedentary time is now recognized as an independent "
        "health risk factor, sometimes called \u201csitting is the new smoking.\u201d "
        "I investigated whether sedentary time predicts sleep duration and whether "
        "being active protects against being sedentary."
    )

    add_wide_figure(doc, SEDENTARY / "Sedentary_Quadrants.png",
                    "Figure 11: Quadrant analysis classifying days by activity level "
                    "and sedentary time, with sleep comparison across quadrants.")

    add_text(doc,
        "The \u201cactive couch potato\u201d phenomenon appeared clearly in the data: "
        "some participants were both highly active (meeting exercise guidelines) and "
        "highly sedentary (sitting for 10+ hours). This shows that active minutes and "
        "sedentary minutes are partially independent behavioral dimensions, not "
        "simple opposites. Sleep duration did not vary significantly across the "
        "four quadrants."
    )

    # ── Recovery ─────────────────────────────────────────────────────────
    add_heading(doc, "Recovery Analysis", level=2)

    add_text(doc,
        "I tested the \u201ccompensatory rest\u201d hypothesis: after a high-activity day "
        "(above each person\u2019s own average), does the person sleep more that night? "
        "This used a within-person design, comparing each participant to themselves "
        "rather than comparing different people."
    )

    add_wide_figure(doc, RECOVERY / "Recovery_Analysis.png",
                    "Figure 12: Recovery analysis \u2014 sleep duration after above-average "
                    "vs. below-average activity days, individual variation, and "
                    "continuous relationship.")

    add_text(doc,
        "The within-person recovery effect was not significant. After high-activity "
        "days, participants did not consistently sleep more. I also tested the "
        "reverse direction (does sleep predict next-day activity?) and found no "
        "significant effect in either direction."
    )

    add_figure(doc, RECOVERY / "Recovery_DoseResponse.png",
               "Figure 13: Dose-response analysis \u2014 sleep duration by activity "
               "quartile.")

    add_text(doc,
        "The dose-response quartile analysis showed no clear trend: the lowest and "
        "highest activity quartiles had similar sleep durations. This is consistent "
        "with Atoui et al. (2021), who found that daily bidirectional associations "
        "between sleep and physical activity were not supported across 33 studies."
    )

    # ── Individual Patterns ──────────────────────────────────────────────
    add_heading(doc, "Individual-Level Patterns and Simpson\u2019s Paradox", level=2)

    add_text(doc,
        "Perhaps the most important extended analysis examined what happens when you "
        "look at each person individually rather than at group averages. I calculated "
        "each person\u2019s own correlation between daily steps and nightly sleep, and "
        "compared these individual-level patterns to the group-level trend."
    )

    add_wide_figure(doc, INDIVIDUAL / "Individual_Simpsons_Paradox.png",
                    "Figure 14: Simpson\u2019s Paradox check \u2014 each person\u2019s "
                    "steps-sleep correlation (left) and distribution of individual "
                    "correlations (right).")

    add_text(doc,
        "This revealed Simpson\u2019s Paradox: the group-level correlation between "
        "activity and sleep pointed in one direction, but many individuals showed the "
        "opposite pattern. Some people slept more after active days; others slept less. "
        "The group average completely hides this individual variation."
    )

    add_wide_figure(doc, INDIVIDUAL / "Individual_ThreeLevels.png",
                    "Figure 15: Three-level comparison \u2014 pooled correlation, "
                    "between-person correlation, and within-person correlation.")

    add_text(doc,
        "The three-level comparison (pooled vs. between-person vs. within-person) "
        "confirmed that the relationship between activity and sleep changes depending "
        "on the level of analysis. This means one-size-fits-all health advice like "
        "\u201cexercise more to sleep better\u201d is likely to be wrong for many "
        "individuals, even if it holds weakly on average."
    )

    doc.add_page_break()


def build_discussion(doc):
    """Discussion section - reframed narrative."""
    add_heading(doc, "Discussion")

    add_heading(doc, "What I Expected vs. What I Found", level=2)
    add_text(doc,
        "I started this project expecting to confirm what health websites and fitness "
        "apps tell us. I thought the data would show clear, strong connections: more "
        "exercise leads to better sleep, which leads to lower heart rate. It seemed "
        "obvious. The data disagreed."
    )

    add_heading(doc, "Three Key Discoveries", level=2)

    add_text(doc,
        "Discovery 1: Weekend sleep recovery is real and large. Participants slept "
        "54 minutes more on weekends (p = 0.003). This is consistent with \u201csocial "
        "jet lag\u201d research (Wittmann et al., 2006). Our social schedules force us "
        "into patterns that do not match our biology, and weekends are when we try to "
        "catch up. Published research suggests this weekend recovery may actually "
        "protect against mortality (\u00c5kerstedt et al., 2019), but the fact that "
        "people need to recover signals chronic weekday sleep debt.",
        bold=True
    )

    add_text(doc,
        "Discovery 2: Common health assumptions do not automatically hold in real "
        "data. Neither the exercise\u2192sleep connection (p = 0.18) nor the "
        "sleep\u2192heart rate connection (p = 0.66) was statistically significant. "
        "Effect sizes were negligible to small (Cohen\u2019s d < 0.3 for both). This "
        "is not because exercise and sleep are unrelated \u2014 meta-analyses show "
        "a real but small effect (Kredlow et al., 2015). It means the effect is "
        "too small to detect in 35 people using consumer-grade data, which is "
        "exactly what matters for real-world health apps.",
        bold=True
    )

    add_text(doc,
        "Discovery 3: Individual differences dominate everything. When I looked at "
        "person-level patterns instead of group averages, I found enormous variation. "
        "Some people\u2019s activity and sleep were positively correlated; others showed "
        "the opposite. The relationship between sleep and activity actually reversed "
        "direction depending on whether you looked at the group level or within "
        "individuals (Simpson\u2019s Paradox). This means one-size-fits-all health "
        "advice is likely to be wrong for many people.",
        bold=True
    )

    add_heading(doc, "Connection to Published Research", level=2)
    add_text(doc,
        "My null results are not a failure \u2014 they are consistent with what "
        "researchers with much larger samples are finding. Kredlow et al. (2015) "
        "showed that even across 66 studies, the exercise-sleep effect is small. "
        "Zhao et al. (2023) found a non-significant overall effect in randomized "
        "trials. Atoui et al. (2021) found that daily bidirectional associations "
        "between sleep and physical activity are weak and inconsistent."
    )

    add_text(doc,
        "The difference is that I am testing these assumptions specifically with "
        "consumer wearable data \u2014 the kind of data health apps use to make "
        "recommendations to real people. If these assumed connections do not reliably "
        "appear in Fitbit data, we need to think carefully about what health "
        "recommendations these devices should make."
    )

    add_heading(doc, "Limitations", level=2)
    add_text(doc,
        "The biggest limitation is sample size: 35 people with activity data, but "
        "only 12\u201315 with complete heart rate and sleep overlap. This limits "
        "statistical power, especially for detecting small effects. The data also "
        "comes from 2016 and was collected through Amazon Mechanical Turk, so I do "
        "not know the participants\u2019 ages, health conditions, or medications."
    )

    add_text(doc,
        "The Fitbit devices themselves are another limitation. Published validation "
        "studies show they overestimate total sleep time and miss some wakefulness "
        "periods (Haghayegh et al., 2019). For my next project, I would want to "
        "collect my own data with newer devices and known demographics."
    )

    add_text(doc,
        "Additionally, this is an observational study \u2014 I cannot prove causation. "
        "The cross-sectional design means I am observing associations, not testing "
        "whether changing one variable causes changes in another."
    )

    add_heading(doc, "Strengths", level=2)
    add_text(doc,
        "Despite the limitations, this project has several strengths. It uses real-world "
        "data from actual people going about their daily lives, which gives the findings "
        "ecological validity. I pre-registered my hypotheses before analyzing the data. "
        "I reported effect sizes alongside p-values, which is considered best practice "
        "in modern statistics. I conducted analyses at multiple levels (group, "
        "within-person, individual), revealing patterns that a single-level analysis "
        "would miss. And I honestly reported null results rather than cherry-picking "
        "only the significant finding."
    )


def build_conclusion(doc):
    """Conclusion and future directions."""
    add_heading(doc, "Conclusion")

    add_text(doc,
        "This project tested three common health assumptions against real Fitbit "
        "wearable data from 35 adults tracked over two months. Only one of three "
        "hypotheses was supported: people do sleep about an hour more on weekends "
        "(p = 0.003), consistent with the social jet lag phenomenon. The expected "
        "links between exercise and sleep (p = 0.18) and between sleep and resting "
        "heart rate (p = 0.66) did not appear in the data."
    )

    add_text(doc,
        "Extended analyses revealed that sleep consistency varies enormously between "
        "individuals, that activity-sleep relationships reverse direction for different "
        "people (Simpson\u2019s Paradox), and that individual patterns often contradict "
        "group-level trends. These findings suggest that generic health recommendations "
        "like \u201cexercise more to sleep better\u201d may not apply to everyone equally."
    )

    add_heading(doc, "Future Directions", level=2)
    directions = [
        "Collect my own data with known demographics (age, sex, health conditions) "
        "and newer Fitbit models with SpO\u2082 and HRV sensors for better sleep "
        "quality measurement.",
        "Focus on sleep consistency as the primary outcome, since published research "
        "shows regularity may matter more than duration (Windred et al., 2024).",
        "Test personalized models: instead of asking \u201cdoes exercise help sleep on "
        "average?\u201d ask \u201cfor which people does exercise help sleep, and why?\u201d",
        "Add a controlled intervention: have participants increase activity for two "
        "weeks and measure the within-person sleep change.",
        "Use a longer monitoring period (3\u20136 months) for better statistical power "
        "and more stable individual patterns.",
    ]
    for i, d in enumerate(directions, 1):
        add_text(doc, f"{i}. {d}")

    add_heading(doc, "The Bigger Lesson", level=2)
    add_text(doc,
        "Science is not about confirming what we expect. It is about testing ideas "
        "honestly and learning from whatever the data shows \u2014 including when it "
        "shows that our assumptions were wrong. Two of my three hypotheses were not "
        "supported, and that taught me more about health data than three "
        "\u201cconfirmed\u201d hypotheses would have."
    )

    doc.add_page_break()


def build_bibliography(doc):
    """Bibliography section - APA format."""
    add_heading(doc, "Bibliography")

    refs = [
        "\u00c5kerstedt, T., Ghilotti, F., Grotta, A., Zhao, H., Adami, H.-O., "
        "Trolle-Lagerros, Y., & Bellocco, R. (2019). Sleep duration and mortality "
        "\u2014 does weekend sleep matter? Journal of Sleep Research, 28(1), e12712.",

        "Atoui, S., Chevance, G., Romain, A. J., Kingsbury, C., Lachance, J. P., "
        "& Bernard, P. (2021). Daily associations between sleep and physical "
        "activity: A systematic review and meta-analysis. Sleep Medicine Reviews, "
        "57, 101426.",

        "Brinton, J. E., Keating, M. D., Ortiz, A. M., Evenson, K. R., & "
        "Furberg, R. D. (2017). Establishing linkages between distributed survey "
        "responses and consumer wearable device datasets: A pilot protocol. JMIR "
        "Research Protocols, 6(4), e66.",

        "Dhingra, L. S., Aminorroaya, A., Oikonomou, E. K., Nargesi, A. A., "
        "Wilson, F. P., Krumholz, H. M., & Khera, R. (2025). AI shown to help "
        "predict hospitalization risks using Fitbit data. Heart Rhythm.",

        "Falck, R. S., Stamatakis, E., & Liu-Ambrose, T. (2021). The athlete\u2019s "
        "sleep paradox. British Journal of Sports Medicine, 55(16), 887\u2013888.",

        "Haghayegh, S., Khoshnevis, S., Smolensky, M. H., Diller, K. R., & "
        "Castriotta, R. J. (2019). Accuracy of wristband Fitbit models in assessing "
        "sleep: Systematic review and meta-analysis. Journal of Medical Internet "
        "Research, 21(11), e16273.",

        "Huang, T., Mariani, S., & Redline, S. (2020). Sleep irregularity and risk "
        "of cardiovascular events: The Multi-Ethnic Study of Atherosclerosis. "
        "Journal of the American College of Cardiology, 75(9), 991\u2013999.",

        "Kim, A. (2020, January 16). Your Fitbit could help health officials predict "
        "flu outbreaks in real-time. CNN.",

        "Kredlow, M. A., Capozzoli, M. C., Hearon, B. A., Calkins, A. W., & "
        "Otto, M. W. (2015). The effects of physical activity on sleep: A "
        "meta-analytic review. Journal of Behavioral Medicine, 38(3), 427\u2013449.",

        "Perez, M. V., Mahaffey, K. W., Hedlin, H., et al. (2019). Large-scale "
        "assessment of a smartwatch to identify atrial fibrillation. New England "
        "Journal of Medicine, 381(20), 1909\u20131917.",

        "Phillips, A. J. K., Clerx, W. M., O\u2019Brien, C. S., et al. (2017). "
        "Irregular sleep/wake patterns are associated with poorer academic "
        "performance and delayed circadian and sleep/wake timing. Scientific "
        "Reports, 7(1), 3216.",

        "Roenneberg, T., Allebrandt, K. V., Merrow, M., & Vetter, C. (2012). "
        "Social jetlag and obesity. Current Biology, 22(10), 939\u2013943.",

        "University Hospitals. (2022). Smartwatches and health: What can they "
        "detect? University Hospitals.",

        "Windred, D. P., Burns, A. C., Lane, J. M., et al. (2024). Sleep "
        "regularity is a stronger predictor of mortality risk than sleep duration: "
        "A prospective cohort study. Sleep, 47(1), zsad253.",

        "Wittmann, M., Dinich, J., Merrow, M., & Roenneberg, T. (2006). Social "
        "jetlag: Misalignment of biological and social time. Chronobiology "
        "International, 23(1\u20132), 497\u2013509.",

        "Zhao, H., Lu, C., & Yi, C. (2023). Effects of physical activity on sleep "
        "quality: A systematic review and meta-analysis of randomized controlled "
        "trials. International Journal of Environmental Research and Public Health, "
        "20(3), 1864.",
    ]

    for ref in refs:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.5)
        p.paragraph_format.first_line_indent = Inches(-0.5)
        run = p.add_run(ref)
        run.font.size = Pt(11)
        run.font.name = "Calibri"


def build_appendix(doc):
    """Appendix with GitHub links."""
    add_heading(doc, "Appendix")

    add_text(doc,
        "All code for this project is publicly available on GitHub:"
    )

    add_text(doc,
        "Repository: https://github.com/dantohe/ScienceFair2025",
        bold=True
    )

    add_text(doc,
        "The repository contains the original analysis notebooks "
        "(Hypothesis_1_Sleep_vs_RHR.ipynb, Hypothesis_2_Activity_vs_Sleep.ipynb, "
        "Hypothesis_3_Weekday_vs_Weekend.ipynb) as well as the extended analysis "
        "notebooks created for this updated report."
    )

    add_heading(doc, "Analysis Notebooks", level=2)
    notebooks = [
        "Enhanced_Statistical_Analysis.ipynb \u2014 Effect sizes, CIs, dose-response, "
        "and confounding control for all three hypotheses",
        "Correlation_Analysis.ipynb \u2014 Full variable correlation matrix and "
        "significance testing",
        "Sleep_Consistency_Analysis.ipynb \u2014 Per-person sleep variability and "
        "consistent vs. variable sleeper comparison",
        "Sedentary_Behavior.ipynb \u2014 Sedentary time analysis and \u201cactive "
        "couch potato\u201d quadrant classification",
        "Day_of_Week_Profile.ipynb \u2014 7-day rhythm profiles with ANOVA and "
        "pairwise tests",
        "Recovery_Analysis.ipynb \u2014 Within-person compensatory rest analysis "
        "and bidirectional test",
        "Individual_Patterns.ipynb \u2014 Person-level variability, spaghetti plots, "
        "and Simpson\u2019s Paradox check",
    ]
    for nb in notebooks:
        p = doc.add_paragraph(nb, style="List Bullet")


# ── Main ─────────────────────────────────────────────────────────────────

def main():
    # Verify key figures exist
    key_figs = [
        ENHANCED / "H1_Enhanced_Groups.png",
        ENHANCED / "H2_Enhanced.png",
        ENHANCED / "H3_Enhanced.png",
        CORR / "Correlation_Heatmap.png",
    ]
    missing = [f for f in key_figs if not f.exists()]
    if missing:
        print(f"WARNING: Missing figures: {missing}")
        print("Run the analysis notebooks first to generate all figures.")
        return

    doc = Document()

    # Page setup
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)

    # Default font
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(12)

    # Build all sections
    build_title_page(doc)
    build_abstract(doc)
    build_introduction(doc)
    build_methods(doc)
    build_results_hypotheses(doc)
    build_results_extended(doc)
    build_discussion(doc)
    build_conclusion(doc)
    build_bibliography(doc)
    build_appendix(doc)

    doc.save(str(OUTPUT))
    print(f"Created {OUTPUT}")

    # Count elements
    paras = len(doc.paragraphs)
    images = sum(1 for p in doc.paragraphs for r in p.runs
                 if r._element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'))
    print(f"Paragraphs: {paras}")
    print(f"Sections: Title, Abstract, Introduction, Methods, Results (H1-H3), "
          f"Extended Analyses, Discussion, Conclusion, Bibliography, Appendix")


if __name__ == "__main__":
    main()
