# Do Popular Health Assumptions Survive Real Data?

**Testing Sleep, Activity, and Heart Rate Relationships with Fitbit Wearables**

Anna Antohe | 8th Grade | Challenge School | Junior Medicine & Health Sciences

2nd Place, DMRSEF Regional Science Fair | CSEF 2026 Finalist

---

## Project Overview

Millions of people wear fitness trackers and receive health recommendations based on assumed relationships between physical activity, sleep, and heart rate. This project tested three such assumptions using real Fitbit data from 35 adults collected over two months.

### Three Hypotheses Tested

| Hypothesis | p-value | Cohen's d | Result |
|---|---|---|---|
| H1: More sleep produces lower next-day resting heart rate | 0.66 | 0.10 (negligible) | Not supported |
| H2: Meeting WHO 150-min activity guideline leads to longer sleep | 0.18 | 0.27 (small) | Not supported |
| H3: People sleep longer on weekends than weekdays | 0.003 | 0.29 (small) | **Supported (+54 min)** |

Two of three common health assumptions did not hold up. The weekend sleep finding is consistent with "social jet lag" research (Wittmann et al., 2006). Extended analyses revealed that individual differences dominate group patterns (Simpson's Paradox), suggesting personalized health guidance is needed rather than one-size-fits-all advice.

---

## Repository Structure

```
.
├── EDA.ipynb                          # Exploratory data analysis
├── Good_Sleep_and_Next_Day_RHR.ipynb  # Hypothesis 1: sleep → heart rate
├── Very_Active_Minutes_Have_Better_Sleep.ipynb  # Hypothesis 2: exercise → sleep
├── Weekend_vs_Weekday_Behavior.ipynb  # Hypothesis 3: weekend vs weekday
│
├── Stats_Award_Submission.ipynb       # Stats Award entry (figure + analysis)
├── Stats_Award_Submission.pdf         # Stats Award PDF submission
├── Stats_Award_Figure.png             # Summary figure for Stats Award
├── build_stats_award_pdf.py           # Script to generate Stats Award PDF
│
├── data/                              # Raw Fitbit CSV data (two collection periods)
├── visuals/                           # Figures from original analysis notebooks
├── documents/                         # Original competition materials (regional fair)
│
└── csef-preparation/                  # CSEF state competition materials
    ├── ABSTRACT.md                    # 248-word abstract
    ├── NARRATIVE.md                   # Project narrative and interview framing
    ├── LITERATURE_REVIEW.md           # 12 published papers with annotations
    ├── INTERVIEW_PREP.md              # Interview guide with 15 Q&A pairs
    │
    ├── CSEF_2026_Report.docx          # Full written report (15 figures, 16 refs)
    ├── CSEF_2026_Slides.pptx          # 12-slide digital presentation
    ├── Science_Fair_Poster_TriFold.pptx  # 48x36" poster for tri-fold board
    ├── Interview_Prep.docx            # Interview prep (Google Docs format)
    ├── Mock_Interview_Questions.docx  # 74 judge simulation questions
    ├── Statistical_Tools_Glossary.docx  # 23 statistical methods explained
    │
    ├── build_report.py                # Generates CSEF_2026_Report.docx
    ├── build_slides.py                # Generates CSEF_2026_Slides.pptx
    ├── build_poster_trifold.py        # Generates poster PPTX
    ├── build_interview_prep.py        # Generates Interview_Prep.docx
    ├── build_mock_interview.py        # Generates Mock_Interview_Questions.docx
    ├── build_stats_glossary.py        # Generates Statistical_Tools_Glossary.docx
    ├── plot_style.py                  # Shared visualization styling
    │
    ├── enhanced_stats/                # Figures: effect sizes, CIs, dose-response
    ├── correlation/                   # Figures: correlation matrix heatmap
    ├── sleep_consistency/             # Figures: sleep regularity analysis
    ├── sedentary/                     # Figures: sedentary behavior analysis
    ├── day_of_week/                   # Figures: 7-day activity/sleep profiles
    ├── recovery/                      # Figures: post-exercise recovery
    └── individual/                    # Figures: Simpson's Paradox, spaghetti plots
```

---

## Data

Public Fitbit dataset from Kaggle (Brinton et al., 2017), collected via Amazon Mechanical Turk. 35 adults, March-May 2016.

- **Activity data:** 35 participants (daily steps, active minutes, sedentary time)
- **Sleep data:** 24 participants (minute-by-minute sleep records)
- **Heart rate data:** 15 participants (second-by-second readings)
- **All three domains:** 12 participants

---

## Statistical Methods

- Welch's independent t-tests for group comparisons
- Cohen's d effect sizes (not just p-values)
- 95% confidence intervals
- Pearson correlations with significance testing
- Partial correlation for confounding control
- Dose-response regression (R²)
- ANOVA for multi-group comparisons (day-of-week)
- Within-person paired designs (recovery analysis)
- Simpson's Paradox analysis (individual vs. group patterns)

Significance level set a priori at α = 0.05.

---

## Key References

- Kredlow et al. (2015). Exercise and sleep meta-analysis (66 studies). *J Behav Med.*
- Zhao et al. (2023). Physical activity and sleep RCT meta-analysis. *IJERPH.*
- Wittmann et al. (2006). Social jetlag. *Chronobiol Int.*
- Windred et al. (2024). Sleep regularity and mortality. *Sleep.*
- Haghayegh et al. (2019). Fitbit sleep accuracy validation. *J Med Internet Res.*

---

## How to Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib seaborn scipy jupyter python-pptx python-docx reportlab Pillow
jupyter lab
```

Open notebooks in order: `EDA.ipynb` → `Good_Sleep_and_Next_Day_RHR.ipynb` → `Very_Active_Minutes_Have_Better_Sleep.ipynb` → `Weekend_vs_Weekday_Behavior.ipynb`

To regenerate CSEF materials, run the build scripts in `csef-preparation/`.
