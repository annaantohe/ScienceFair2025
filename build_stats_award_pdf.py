"""
Build the Stats Award PDF submission for the David Young Award
for the Best Use of Statistics at CSEF 2026.

Generates: Stats_Award_Submission.pdf
"""

from pathlib import Path

# Try reportlab first, fall back to matplotlib-based PDF
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    USE_REPORTLAB = True
except ImportError:
    USE_REPORTLAB = False

from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import textwrap


def build_with_reportlab():
    """Build a polished PDF using reportlab."""
    output_path = "Stats_Award_Submission.pdf"
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        topMargin=0.6 * inch,
        bottomMargin=0.5 * inch,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        "AwardTitle",
        parent=styles["Title"],
        fontSize=16,
        leading=20,
        spaceAfter=4,
        alignment=TA_CENTER,
    )
    subtitle_style = ParagraphStyle(
        "AwardSubtitle",
        parent=styles["Normal"],
        fontSize=11,
        leading=14,
        spaceAfter=2,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#555555"),
    )
    body_style = ParagraphStyle(
        "AwardBody",
        parent=styles["Normal"],
        fontSize=10.5,
        leading=14.5,
        spaceAfter=8,
        alignment=TA_JUSTIFY,
    )
    bold_style = ParagraphStyle(
        "AwardBold",
        parent=body_style,
        fontSize=11,
        leading=14,
        spaceAfter=4,
        fontName="Helvetica-Bold",
    )
    section_style = ParagraphStyle(
        "SectionHead",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        spaceBefore=12,
        spaceAfter=4,
        textColor=colors.HexColor("#2C3E50"),
    )

    elements = []

    # Title block
    elements.append(Paragraph("Stats Award Submission", title_style))
    elements.append(Paragraph(
        "The David Young Award for the Best Use of Statistics", subtitle_style
    ))
    elements.append(Spacer(1, 4))
    elements.append(Paragraph(
        "Do Popular Health Assumptions Survive Real Data?<br/>"
        "Testing Sleep, Activity, and Heart Rate Relationships with Fitbit Wearables",
        ParagraphStyle("ProjTitle", parent=subtitle_style, fontSize=10, leading=13)
    ))
    elements.append(Paragraph(
        "Anna Antohe &nbsp;|&nbsp; Junior Medicine &amp; Health Sciences",
        ParagraphStyle("Author", parent=subtitle_style, fontSize=10, spaceAfter=6)
    ))
    elements.append(Spacer(1, 6))

    # Figure
    fig_path = Path("Stats_Award_Figure.png")
    if fig_path.exists():
        img = Image(str(fig_path), width=6.8 * inch, height=2.55 * inch)
        elements.append(img)
        elements.append(Spacer(1, 4))
        elements.append(Paragraph(
            "<i>Figure 1. Statistical summary of three health hypotheses tested with Fitbit data. "
            "Bars show group means with 95% confidence interval error bars. "
            "Each panel reports the independent t-test p-value and Cohen's d effect size.</i>",
            ParagraphStyle("Caption", parent=body_style, fontSize=9, leading=12,
                           textColor=colors.HexColor("#666666"), alignment=TA_CENTER)
        ))

    elements.append(Spacer(1, 8))

    # Significance paragraph
    elements.append(Paragraph("Statistical Significance of the Figure", section_style))

    para1 = (
        "This figure shows the results of testing three common health assumptions using "
        "real Fitbit data from 35 adults collected over two months. Each panel shows the "
        "average for each group along with 95% confidence interval error bars, sample sizes, "
        "p-values, and Cohen's d effect sizes. I included both p-values and effect sizes "
        "because a p-value only tells you if a difference exists, while the effect size "
        "tells you how big that difference actually is."
    )
    elements.append(Paragraph(para1, body_style))

    para2 = (
        "<b>Hypothesis 1</b> tested whether sleeping 7 or more hours leads to a lower "
        "next-day resting heart rate compared to sleeping under 6 hours. The t-test showed "
        "no significant difference (p = 0.66), and the very small effect size (d = 0.10) "
        "tells us that even with way more data, this difference would probably still not "
        "matter. <b>Hypothesis 2</b> tested whether people who get 150 or more minutes of "
        "vigorous activity per week sleep longer. No significant difference was found "
        "(p = 0.18, d = 0.27), and the more-active group actually slept a little less. "
        "<b>Hypothesis 3</b> tested whether people sleep more on weekends. This was the "
        "only supported hypothesis (p = 0.003, d = 0.23). Participants slept about 54 "
        "minutes longer on weekends, which matches what researchers call \"social jet lag,\" "
        "the idea that people build up a sleep debt during the week and catch up on weekends."
    )
    elements.append(Paragraph(para2, body_style))

    para3 = (
        "I thought about statistics at every step of this project. Before running any tests, "
        "I checked how many participants had overlapping data across all three domains "
        "(activity, sleep, and heart rate) and set my significance level at 0.05. I also "
        "checked for confounding variables using partial correlation to make sure activity "
        "was not secretly driving the heart rate results. On top of the group comparisons, "
        "I ran dose-response regressions using the continuous data so my conclusions would "
        "not depend on where I drew the group cutoff lines. Two of my null results match "
        "published meta-analyses (Kredlow et al., 2015; Zhao et al., 2023), which found "
        "similar patterns. This shows that common health assumptions built into fitness "
        "trackers do not always hold up under careful statistical testing."
    )
    elements.append(Paragraph(para3, body_style))

    elements.append(Spacer(1, 6))

    # Summary table
    elements.append(Paragraph("Results Summary Table", section_style))

    table_data = [
        ["Hypothesis", "p-value", "Cohen's d", "Effect Size", "Result"],
        ["H1: Sleep → RHR", "0.66", "0.10", "negligible", "Not supported"],
        ["H2: Exercise → Sleep", "0.18", "0.27", "small", "Not supported"],
        ["H3: Weekend vs Weekday", "0.003*", "0.23", "small", "Supported"],
    ]

    table = Table(table_data, colWidths=[2.0*inch, 0.9*inch, 0.9*inch, 1.0*inch, 1.2*inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C3E50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F5F5")]),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        # Highlight significant row
        ("TEXTCOLOR", (1, 3), (1, 3), colors.HexColor("#2E7D32")),
        ("FONTNAME", (1, 3), (1, 3), "Helvetica-Bold"),
        ("TEXTCOLOR", (-1, 3), (-1, 3), colors.HexColor("#2E7D32")),
        ("FONTNAME", (-1, 3), (-1, 3), "Helvetica-Bold"),
    ]))
    elements.append(table)

    elements.append(Spacer(1, 4))
    elements.append(Paragraph(
        "* Statistically significant at α = 0.05 (set a priori). "
        "Tests: Independent two-sample t-tests (Welch's, unequal variance). "
        "Effect sizes: Cohen's d with pooled standard deviation.",
        ParagraphStyle("Footnote", parent=body_style, fontSize=8.5, leading=11,
                       textColor=colors.HexColor("#888888"))
    ))

    doc.build(elements)
    print(f"Created: {output_path}")


def build_with_matplotlib():
    """Fallback: build a simpler PDF using matplotlib."""
    output_path = "Stats_Award_Submission.pdf"

    with PdfPages(output_path) as pdf:
        # Page 1: Title + Figure
        fig = plt.figure(figsize=(8.5, 11))

        # Title
        fig.text(0.5, 0.95, "Stats Award Submission", fontsize=18, weight="bold",
                 ha="center", va="top")
        fig.text(0.5, 0.925, "The David Young Award for the Best Use of Statistics",
                 fontsize=12, ha="center", va="top", color="0.4")
        fig.text(0.5, 0.905,
                 "Do Popular Health Assumptions Survive Real Data?\n"
                 "Testing Sleep, Activity, and Heart Rate Relationships with Fitbit Wearables",
                 fontsize=10, ha="center", va="top", color="0.5")
        fig.text(0.5, 0.875, "Anna Antohe  |  Junior Medicine & Health Sciences",
                 fontsize=10, ha="center", va="top", color="0.5")

        # Insert the figure image
        fig_path = Path("Stats_Award_Figure.png")
        if fig_path.exists():
            img = mpimg.imread(str(fig_path))
            ax_img = fig.add_axes([0.03, 0.52, 0.94, 0.34])
            ax_img.imshow(img)
            ax_img.axis("off")

            # Caption
            fig.text(0.5, 0.51,
                     "Figure 1. Statistical summary of three health hypotheses tested with Fitbit data.\n"
                     "Bars show group means with 95% CI error bars. Each panel reports p-value and Cohen's d.",
                     fontsize=8, ha="center", va="top", color="0.5", style="italic")

        # Significance paragraph
        fig.text(0.06, 0.475, "Statistical Significance of the Figure",
                 fontsize=12, weight="bold", va="top", color="#2C3E50")

        para = (
            "This figure shows the results of testing three common health assumptions using "
            "real Fitbit data from 35 adults collected over two months. Each panel shows the "
            "average for each group along with 95% confidence interval error bars, sample sizes, "
            "p-values, and Cohen's d effect sizes. I included both p-values and effect sizes "
            "because a p-value only tells you if a difference exists, while the effect size "
            "tells you how big that difference actually is.\n\n"
            "Hypothesis 1 tested whether sleeping 7 or more hours leads to a lower next-day "
            "resting heart rate compared to sleeping under 6 hours. The t-test showed no "
            "significant difference (p = 0.66), and the very small effect size (d = 0.10) "
            "tells us that even with way more data, this difference would probably still not "
            "matter. Hypothesis 2 tested whether people who get 150 or more minutes of vigorous "
            "activity per week sleep longer. No significant difference was found (p = 0.18, "
            "d = 0.27), and the more-active group actually slept a little less. Hypothesis 3 "
            "tested whether people sleep more on weekends. This was the only supported hypothesis "
            "(p = 0.003, d = 0.23). Participants slept about 54 minutes longer on weekends, "
            "which matches what researchers call \"social jet lag,\" the idea that people build "
            "up a sleep debt during the week and catch up on weekends.\n\n"
            "I thought about statistics at every step of this project. Before running any tests, "
            "I checked how many participants had overlapping data and set my significance level "
            "at 0.05. I also checked for confounding variables using partial correlation and ran "
            "dose-response regressions using the continuous data so my conclusions would not "
            "depend on where I drew the group cutoff lines. Two of my null results match "
            "published meta-analyses (Kredlow et al., 2015; Zhao et al., 2023), which shows "
            "that common health assumptions built into fitness trackers do not always hold up "
            "under careful statistical testing."
        )

        fig.text(0.06, 0.45, para, fontsize=9, va="top", ha="left",
                 wrap=True, transform=fig.transFigure,
                 fontfamily="sans-serif", linespacing=1.5,
                 bbox=dict(boxstyle="square,pad=0", facecolor="white", edgecolor="none"))

        # Results table as text
        fig.text(0.06, 0.12, "Results Summary", fontsize=11, weight="bold", color="#2C3E50")

        table_text = (
            "Hypothesis                      p-value    Cohen's d    Effect        Result\n"
            "─────────────────────────────────────────────────────────────────────────────\n"
            "H1: Sleep → RHR                 0.66       0.10         negligible    Not supported\n"
            "H2: Exercise → Sleep            0.18       0.27         small         Not supported\n"
            "H3: Weekend vs Weekday          0.003*     0.23         small         Supported\n"
            "─────────────────────────────────────────────────────────────────────────────\n"
            "* Significant at α = 0.05 | Tests: Welch's t-test | Effect sizes: Cohen's d"
        )
        fig.text(0.06, 0.105, table_text, fontsize=8, va="top", fontfamily="monospace",
                 linespacing=1.6)

        plt.axis("off")
        pdf.savefig(fig, bbox_inches="tight")
        plt.close()

    print(f"Created: {output_path}")


if __name__ == "__main__":
    if USE_REPORTLAB:
        print("Using reportlab for polished PDF...")
        build_with_reportlab()
    else:
        print("reportlab not found, using matplotlib fallback...")
        build_with_matplotlib()
