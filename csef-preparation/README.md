# CSEF 2026 Preparation Materials

Competition materials for the Colorado Science & Engineering Fair, April 9-10, 2026 at CSU.

## Deliverables

| File | Description |
|---|---|
| `CSEF_2026_Report.docx` | Full written report (15 figures, 16 references) |
| `CSEF_2026_Slides.pptx` | 12-slide digital presentation |
| `Science_Fair_Poster_TriFold.pptx` | 48x36" poster (tri-fold layout) |
| `Interview_Prep.docx` | Interview guide with opening pitch and 15 Q&A pairs |
| `Mock_Interview_Questions.docx` | 74 judge simulation questions with model answers |
| `Statistical_Tools_Glossary.docx` | 23 statistical methods explained |

## Reference Documents

| File | Description |
|---|---|
| `ABSTRACT.md` | 248-word abstract |
| `NARRATIVE.md` | Project narrative reframe and interview framing guide |
| `LITERATURE_REVIEW.md` | 12 published papers with annotations |
| `INTERVIEW_PREP.md` | Interview prep (markdown source) |

## Build Scripts

All deliverables are reproducible. Run `python <script>` to regenerate.

| Script | Generates |
|---|---|
| `build_report.py` | `CSEF_2026_Report.docx` |
| `build_slides.py` | `CSEF_2026_Slides.pptx` |
| `build_poster_trifold.py` | `Science_Fair_Poster_TriFold.pptx` |
| `build_interview_prep.py` | `Interview_Prep.docx` |
| `build_mock_interview.py` | `Mock_Interview_Questions.docx` |
| `build_stats_glossary.py` | `Statistical_Tools_Glossary.docx` |

## Analysis Figures

Generated figures used by the poster and report, organized by analysis topic:

- `enhanced_stats/` - Effect sizes, confidence intervals, dose-response
- `correlation/` - Correlation matrix heatmap
- `sleep_consistency/` - Sleep regularity analysis
- `sedentary/` - Sedentary behavior analysis
- `day_of_week/` - 7-day activity/sleep profiles
- `recovery/` - Post-exercise recovery analysis
- `individual/` - Simpson's Paradox, individual trajectories

## Shared

- `plot_style.py` - Color palette, fonts, and helpers for consistent figure styling
