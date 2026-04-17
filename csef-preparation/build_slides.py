"""
Build the 12-page CSEF poster presentation.

Generates a 16:9 widescreen PPTX with figures from the analysis notebooks
and text from the planning docs. Poster-style: big figures, bullet points,
callout boxes.

Usage:
    python build_slides.py

Output:
    CSEF_2026_Slides.pptx  (in this directory)
"""

import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

# ── Paths ────────────────────────────────────────────────────────────────
BASE = Path(__file__).parent
FIGS = {
    "h1_groups": BASE / "enhanced_stats" / "H1_Enhanced_Groups.png",
    "h1_dose": BASE / "enhanced_stats" / "H1_Dose_Response.png",
    "h2": BASE / "enhanced_stats" / "H2_Enhanced.png",
    "h3": BASE / "enhanced_stats" / "H3_Enhanced.png",
    "heatmap": BASE / "correlation" / "Correlation_Heatmap.png",
    "weekly_combined": BASE / "day_of_week" / "Weekly_Combined_Profile.png",
    "consistency": BASE / "sleep_consistency" / "Sleep_Consistency_Comparison.png",
    "simpsons": BASE / "individual" / "Individual_Simpsons_Paradox.png",
    "recovery_dose": BASE / "recovery" / "Recovery_DoseResponse.png",
}
OUTPUT = BASE / "CSEF_2026_Slides.pptx"

# ── Colors ───────────────────────────────────────────────────────────────
BLUE = RGBColor(0x4A, 0x90, 0xE2)
GREEN = RGBColor(0x66, 0xC2, 0xA5)
CORAL = RGBColor(0xF8, 0x71, 0x71)
GOLD = RGBColor(0xF7, 0xD3, 0x58)
CHARCOAL = RGBColor(0x2D, 0x34, 0x36)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF5, 0xF5, 0xF5)
MED_GRAY = RGBColor(0xE0, 0xE0, 0xE0)
DARK_GRAY = RGBColor(0x55, 0x55, 0x55)
LIGHT_BLUE_BG = RGBColor(0xEB, 0xF3, 0xFC)
LIGHT_GREEN_BG = RGBColor(0xE8, 0xF5, 0xE9)
LIGHT_CORAL_BG = RGBColor(0xFD, 0xED, 0xED)

# ── Dimensions ───────────────────────────────────────────────────────────
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MARGIN = Inches(0.6)
CONTENT_W = SLIDE_W - 2 * MARGIN
CONTENT_TOP = Inches(1.4)  # below title
CONTENT_H = SLIDE_H - CONTENT_TOP - Inches(0.5)  # leave footer space

# ── Font names ───────────────────────────────────────────────────────────
FONT_TITLE = "Calibri"
FONT_BODY = "Calibri"


# ── Helpers ──────────────────────────────────────────────────────────────

def add_image_fitted(slide, image_path, left, top, max_width, max_height):
    """Add an image maintaining aspect ratio within max bounds. Returns the shape."""
    img = Image.open(image_path)
    w, h = img.size
    scale = min(max_width / w, max_height / h)
    final_w = int(w * scale)
    final_h = int(h * scale)
    pic = slide.shapes.add_picture(str(image_path), left, top, final_w, final_h)
    return pic


def add_textbox(slide, left, top, width, height):
    """Add a text box shape and return it."""
    return slide.shapes.add_textbox(left, top, width, height)


def set_text(tf, text, font_size=14, bold=False, color=CHARCOAL,
             alignment=PP_ALIGN.LEFT, font_name=FONT_BODY, space_after=Pt(6)):
    """Set the first paragraph in a text frame."""
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    p.space_after = space_after
    return p


def add_para(tf, text, font_size=14, bold=False, color=CHARCOAL,
             alignment=PP_ALIGN.LEFT, font_name=FONT_BODY, space_after=Pt(6),
             bullet=False):
    """Add a paragraph to an existing text frame."""
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    p.space_after = space_after
    if bullet:
        p.level = 0
    return p


def add_slide_title(slide, text, subtitle=None):
    """Add a consistent title bar at the top of a slide."""
    # Title background strip
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, Inches(1.15)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    # Title text
    txBox = add_textbox(slide, MARGIN, Inches(0.15), CONTENT_W, Inches(0.7))
    set_text(txBox.text_frame, text, font_size=28, bold=True, color=WHITE,
             font_name=FONT_TITLE, alignment=PP_ALIGN.LEFT)

    if subtitle:
        add_para(txBox.text_frame, subtitle, font_size=14, bold=False,
                 color=RGBColor(0xD0, 0xE4, 0xFA), alignment=PP_ALIGN.LEFT,
                 space_after=Pt(0))


def add_rounded_box(slide, left, top, width, height, fill_color, text="",
                    font_size=13, text_color=CHARCOAL, bold=False,
                    alignment=PP_ALIGN.LEFT):
    """Add a rounded-rectangle callout box with optional text."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    # Reduce corner rounding
    shape.adjustments[0] = 0.05

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.1)
    tf.margin_bottom = Inches(0.1)

    if text:
        set_text(tf, text, font_size=font_size, bold=bold, color=text_color,
                 alignment=alignment, space_after=Pt(2))
    return shape


def add_badge(slide, left, top, text, bg_color, text_color=WHITE):
    """Add a small colored badge (e.g., 'SUPPORTED' / 'NOT SUPPORTED')."""
    width = Inches(1.8) if len(text) < 12 else Inches(2.2)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.35)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.fill.background()
    shape.adjustments[0] = 0.15

    tf = shape.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = text_color
    p.font.name = FONT_BODY
    p.alignment = PP_ALIGN.CENTER
    return shape


def add_footer(slide, text="Anna Antohe | Challenge School | CSEF 2026"):
    """Add a subtle footer line."""
    txBox = add_textbox(slide, MARGIN, SLIDE_H - Inches(0.4),
                        CONTENT_W, Inches(0.3))
    set_text(txBox.text_frame, text, font_size=9, color=DARK_GRAY,
             alignment=PP_ALIGN.RIGHT, space_after=Pt(0))


# ── Slide builders ───────────────────────────────────────────────────────

def slide_01_title(prs):
    """Title slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank

    # Blue background for full slide
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = RGBColor(0x1A, 0x56, 0x9E)  # darker blue
    bg.line.fill.background()

    # White accent line
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(1.5), Inches(3.3), Inches(10.3), Pt(3)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = WHITE
    line.line.fill.background()

    # Title
    txBox = add_textbox(slide, Inches(1.5), Inches(1.0), Inches(10.3), Inches(2.2))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, "Do Popular Health Assumptions", font_size=36, bold=True,
             color=WHITE, font_name=FONT_TITLE, space_after=Pt(4))
    add_para(tf, "Survive Real Data?", font_size=36, bold=True,
             color=WHITE, font_name=FONT_TITLE, space_after=Pt(12))

    # Subtitle
    txBox2 = add_textbox(slide, Inches(1.5), Inches(3.55), Inches(10.3), Inches(1.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    set_text(tf2, "Testing Sleep, Activity, and Heart Rate Relationships "
             "with Fitbit Wearables", font_size=18, bold=False,
             color=RGBColor(0xD0, 0xE4, 0xFA), space_after=Pt(24))
    add_para(tf2, "Anna Antohe  \u2022  8th Grade  \u2022  Challenge School",
             font_size=16, color=WHITE, space_after=Pt(6))
    add_para(tf2, "Junior Medicine & Health Sciences",
             font_size=14, color=RGBColor(0xA0, 0xC4, 0xE8), space_after=Pt(6))
    add_para(tf2, "Colorado Science & Engineering Fair 2026",
             font_size=14, color=RGBColor(0xA0, 0xC4, 0xE8), space_after=Pt(0))


def slide_02_question(prs):
    """Why this project?"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "Why This Project?")

    # Main content - left side
    txBox = add_textbox(slide, MARGIN, CONTENT_TOP, Inches(8.0), Inches(4.5))
    tf = txBox.text_frame
    tf.word_wrap = True

    set_text(tf,
        "Millions of people wear fitness trackers and receive health "
        "recommendations based on assumed relationships between physical "
        "activity, sleep, and heart rate.",
        font_size=16, space_after=Pt(16))

    add_para(tf,
        "But are those assumptions actually true?",
        font_size=18, bold=True, color=BLUE, space_after=Pt(20))

    add_para(tf,
        "I tested three common health beliefs using real Fitbit data from "
        "35 adults collected over two months. Published meta-analyses show "
        "the exercise\u2013sleep effect is genuinely small (Kredlow et al., 2015) "
        "\u2014 would it even appear in consumer wearable data?",
        font_size=14, space_after=Pt(16))

    add_para(tf,
        "Two of my three hypotheses were NOT supported \u2014 and that turned "
        "out to be the most important discovery.",
        font_size=14, bold=True, space_after=Pt(0))

    # Right-side callout box
    add_rounded_box(slide, Inches(9.2), CONTENT_TOP + Inches(0.2),
                    Inches(3.5), Inches(3.6), LIGHT_BLUE_BG)

    stats_box = add_textbox(slide, Inches(9.4), CONTENT_TOP + Inches(0.4),
                            Inches(3.1), Inches(3.2))
    tf2 = stats_box.text_frame
    tf2.word_wrap = True
    set_text(tf2, "At a Glance", font_size=16, bold=True, color=BLUE,
             space_after=Pt(16))
    add_para(tf2, "35 participants", font_size=20, bold=True,
             color=CHARCOAL, space_after=Pt(4))
    add_para(tf2, "Fitbit wearable data", font_size=12, color=DARK_GRAY,
             space_after=Pt(16))
    add_para(tf2, "2 months", font_size=20, bold=True,
             color=CHARCOAL, space_after=Pt(4))
    add_para(tf2, "March \u2013 May 2016", font_size=12, color=DARK_GRAY,
             space_after=Pt(16))
    add_para(tf2, "3 hypotheses", font_size=20, bold=True,
             color=CHARCOAL, space_after=Pt(4))
    add_para(tf2, "1 supported, 2 not supported", font_size=12, color=DARK_GRAY,
             space_after=Pt(0))

    add_footer(slide)


def slide_03_methods(prs):
    """Data and methods."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "Data and Methods")

    # Left column - Data
    add_rounded_box(slide, MARGIN, CONTENT_TOP, Inches(5.8), Inches(0.45),
                    BLUE, "Dataset", font_size=14, text_color=WHITE, bold=True,
                    alignment=PP_ALIGN.CENTER)

    txBox = add_textbox(slide, MARGIN + Inches(0.2), CONTENT_TOP + Inches(0.6),
                        Inches(5.4), Inches(4.0))
    tf = txBox.text_frame
    tf.word_wrap = True
    set_text(tf, "\u2022  Public Fitbit dataset from Kaggle (Brinton et al., 2017)",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  35 adults recruited via Amazon Mechanical Turk",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  Continuous tracking: March \u2013 May 2016",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  Variables: sleep duration, very active minutes, "
             "resting heart rate, steps, sedentary minutes, calories",
             font_size=13, space_after=Pt(14))

    # Data availability table
    add_para(tf, "Data Availability", font_size=13, bold=True, color=BLUE,
             space_after=Pt(6))
    add_para(tf, "  Activity data:     35 participants",
             font_size=12, space_after=Pt(4), font_name="Courier New")
    add_para(tf, "  Sleep data:        24 participants",
             font_size=12, space_after=Pt(4), font_name="Courier New")
    add_para(tf, "  Heart rate data:   15 participants",
             font_size=12, space_after=Pt(4), font_name="Courier New")
    add_para(tf, "  All three:         12 participants",
             font_size=12, space_after=Pt(0), font_name="Courier New")

    # Right column - Methods
    add_rounded_box(slide, Inches(7.0), CONTENT_TOP, Inches(5.8), Inches(0.45),
                    BLUE, "Statistical Methods", font_size=14, text_color=WHITE,
                    bold=True, alignment=PP_ALIGN.CENTER)

    txBox2 = add_textbox(slide, Inches(7.2), CONTENT_TOP + Inches(0.6),
                         Inches(5.4), Inches(4.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    set_text(tf2, "\u2022  Independent-samples t-tests for group comparisons",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Cohen\u2019s d effect sizes (not just p-values)",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  95% confidence intervals",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Pearson correlations with significance testing",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  ANOVA for day-of-week comparisons",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Dose-response regression (R\u00b2)",
             font_size=13, space_after=Pt(14))

    add_para(tf2, "Analysis Levels", font_size=13, bold=True, color=BLUE,
             space_after=Pt(6))
    add_para(tf2, "\u2022  Group averages (standard approach)",
             font_size=13, space_after=Pt(6))
    add_para(tf2, "\u2022  Within-person (each person vs. themselves)",
             font_size=13, space_after=Pt(6))
    add_para(tf2, "\u2022  Individual-level (person-by-person patterns)",
             font_size=13, space_after=Pt(0))

    add_footer(slide)


def slide_04_hypotheses(prs):
    """Three hypotheses with verdict badges."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "Three Hypotheses Tested")

    y = CONTENT_TOP + Inches(0.1)
    box_h = Inches(1.35)
    gap = Inches(0.2)

    # H1
    h1_box = add_rounded_box(slide, MARGIN, y, CONTENT_W, box_h, LIGHT_CORAL_BG)
    h1_text = add_textbox(slide, MARGIN + Inches(0.3), y + Inches(0.15),
                          Inches(9.5), box_h - Inches(0.2))
    tf = h1_text.text_frame
    tf.word_wrap = True
    set_text(tf, "H1: Sleep Duration \u2192 Resting Heart Rate",
             font_size=16, bold=True, color=CHARCOAL, space_after=Pt(6))
    add_para(tf, "Nights with 7+ hours of sleep produce a lower next-day "
             "resting heart rate than nights with fewer than 6 hours.",
             font_size=13, color=DARK_GRAY, space_after=Pt(0))
    add_badge(slide, Inches(10.5), y + Inches(0.45), "NOT SUPPORTED", CORAL)

    y += box_h + gap

    # H2
    h2_box = add_rounded_box(slide, MARGIN, y, CONTENT_W, box_h, LIGHT_CORAL_BG)
    h2_text = add_textbox(slide, MARGIN + Inches(0.3), y + Inches(0.15),
                          Inches(9.5), box_h - Inches(0.2))
    tf2 = h2_text.text_frame
    tf2.word_wrap = True
    set_text(tf2, "H2: Physical Activity \u2192 Sleep Duration",
             font_size=16, bold=True, color=CHARCOAL, space_after=Pt(6))
    add_para(tf2, "Participants meeting the WHO guideline of 150 minutes of "
             "vigorous activity per week sleep longer than those who do not.",
             font_size=13, color=DARK_GRAY, space_after=Pt(0))
    add_badge(slide, Inches(10.5), y + Inches(0.45), "NOT SUPPORTED", CORAL)

    y += box_h + gap

    # H3
    h3_box = add_rounded_box(slide, MARGIN, y, CONTENT_W, box_h, LIGHT_GREEN_BG)
    h3_text = add_textbox(slide, MARGIN + Inches(0.3), y + Inches(0.15),
                          Inches(9.5), box_h - Inches(0.2))
    tf3 = h3_text.text_frame
    tf3.word_wrap = True
    set_text(tf3, "H3: Weekday vs. Weekend Sleep",
             font_size=16, bold=True, color=CHARCOAL, space_after=Pt(6))
    add_para(tf3, "People sleep longer on weekends than on weekdays.",
             font_size=13, color=DARK_GRAY, space_after=Pt(0))
    add_badge(slide, Inches(10.5), y + Inches(0.45), "SUPPORTED", GREEN)

    # Bottom callout
    y += box_h + gap + Inches(0.1)
    call = add_textbox(slide, Inches(2.0), y, Inches(9.3), Inches(0.6))
    set_text(call.text_frame,
             "Two of three assumptions did not survive testing \u2014 "
             "and that IS the finding.",
             font_size=16, bold=True, color=BLUE, alignment=PP_ALIGN.CENTER,
             space_after=Pt(0))

    add_footer(slide)


def slide_05_h1(prs):
    """H1 results: sleep and heart rate."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "H1: Sleep Duration vs. Resting Heart Rate",
                    "Not Supported")

    # Figure - left side
    add_image_fitted(slide, str(FIGS["h1_groups"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(7.2), Inches(5.0))

    # Stats - right side
    stats_y = CONTENT_TOP + Inches(0.2)
    add_rounded_box(slide, Inches(8.3), stats_y, Inches(4.4), Inches(2.0),
                    LIGHT_GRAY)
    stats = add_textbox(slide, Inches(8.5), stats_y + Inches(0.15),
                        Inches(4.0), Inches(1.8))
    tf = stats.text_frame
    tf.word_wrap = True
    set_text(tf, "Key Statistics", font_size=14, bold=True, color=BLUE,
             space_after=Pt(10))
    add_para(tf, "p = 0.66  (not significant)", font_size=15, bold=True,
             color=CORAL, space_after=Pt(6))
    add_para(tf, "Cohen\u2019s d = 0.10  (negligible)", font_size=13,
             space_after=Pt(6))
    add_para(tf, "R\u00b2 = 0.0001  (dose-response)", font_size=13,
             space_after=Pt(0))

    # Interpretation
    interp = add_textbox(slide, Inches(8.3), stats_y + Inches(2.3),
                         Inches(4.4), Inches(2.8))
    tf2 = interp.text_frame
    tf2.word_wrap = True
    set_text(tf2, "What This Means", font_size=14, bold=True, color=CHARCOAL,
             space_after=Pt(8))
    add_para(tf2,
        "Average resting heart rates were nearly identical across sleep "
        "groups. Even after controlling for same-day activity as a "
        "confounder, no relationship emerged.",
        font_size=12, space_after=Pt(10))
    add_para(tf2,
        "This aligns with Kredlow et al. (2015): the sleep\u2013heart rate "
        "effect is too small to detect in N=15 with consumer-grade devices.",
        font_size=12, color=DARK_GRAY, space_after=Pt(0))

    add_footer(slide)


def slide_06_h2(prs):
    """H2 results: activity and sleep."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "H2: Physical Activity vs. Sleep Duration",
                    "Not Supported")

    # Figure - wide, centered (H2_Enhanced is 4163x1757, ~2.37:1)
    add_image_fitted(slide, str(FIGS["h2"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(9.5), Inches(4.0))

    # Stats box - right side
    stats_y = CONTENT_TOP + Inches(0.2)
    add_rounded_box(slide, Inches(10.3), stats_y, Inches(2.5), Inches(1.8),
                    LIGHT_GRAY)
    stats = add_textbox(slide, Inches(10.4), stats_y + Inches(0.1),
                        Inches(2.3), Inches(1.6))
    tf = stats.text_frame
    tf.word_wrap = True
    set_text(tf, "p = 0.18", font_size=16, bold=True, color=CORAL,
             space_after=Pt(4))
    add_para(tf, "d = 0.27 (small)", font_size=12, space_after=Pt(8))
    add_para(tf, "Less-active group", font_size=12, bold=True,
             space_after=Pt(2))
    add_para(tf, "actually slept", font_size=12, space_after=Pt(2))
    add_para(tf, "slightly MORE", font_size=13, bold=True, color=CORAL,
             space_after=Pt(0))

    # Bottom interpretation
    interp = add_textbox(slide, MARGIN, CONTENT_TOP + Inches(4.3),
                         Inches(12.0), Inches(1.2))
    tf2 = interp.text_frame
    tf2.word_wrap = True
    set_text(tf2,
        "Consistent with published meta-analyses: Zhao et al. (2023) found "
        "the overall effect of physical activity on sleep was NOT statistically "
        "significant (d = 0.02) across 11 randomized controlled trials with "
        "3,599 participants.",
        font_size=13, color=DARK_GRAY, space_after=Pt(0))

    add_footer(slide)


def slide_07_h3(prs):
    """H3 results: weekend patterns - the significant one."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "H3: Weekend vs. Weekday Sleep \u2014 "
                    "Social Jet Lag Confirmed",
                    "Supported  (p = 0.003)")

    # Left figure: H3 Enhanced (4162x1846, ~2.25:1)
    add_image_fitted(slide, str(FIGS["h3"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(6.2), Inches(4.2))

    # Right figure: Weekly Combined Profile (2962x1759, ~1.68:1)
    add_image_fitted(slide, str(FIGS["weekly_combined"]),
                     Inches(6.9), CONTENT_TOP + Inches(0.1),
                     Inches(5.8), Inches(3.5))

    # Stats callout box - bottom center
    stats_y = CONTENT_TOP + Inches(3.9)
    add_rounded_box(slide, Inches(7.0), stats_y, Inches(5.7), Inches(1.7),
                    LIGHT_GREEN_BG)
    stats = add_textbox(slide, Inches(7.2), stats_y + Inches(0.1),
                        Inches(5.3), Inches(1.5))
    tf = stats.text_frame
    tf.word_wrap = True
    set_text(tf, "+54 minutes on weekends  (p = 0.003, d = 0.23)",
             font_size=16, bold=True, color=RGBColor(0x2E, 0x7D, 0x32),
             space_after=Pt(6))
    add_para(tf, "Activity: no change (p = 0.81)", font_size=13,
             space_after=Pt(6))
    add_para(tf, "Consistent with \u201csocial jet lag\u201d "
             "(Wittmann et al., 2006). Weekend recovery may protect against "
             "mortality (\u00c5kerstedt et al., 2019) \u2014 but the need to "
             "recover signals chronic weekday sleep debt.",
             font_size=12, color=DARK_GRAY, space_after=Pt(0))

    add_footer(slide)


def slide_08_correlation(prs):
    """Correlation matrix - the big picture."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "What\u2019s Actually Correlated?",
                    "Full Variable Correlation Matrix")

    # Heatmap figure - left/center (2659x2358, nearly square)
    add_image_fitted(slide, str(FIGS["heatmap"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(6.5), Inches(5.5))

    # Key observations - right side
    obs = add_textbox(slide, Inches(7.5), CONTENT_TOP + Inches(0.2),
                      Inches(5.2), Inches(5.0))
    tf = obs.text_frame
    tf.word_wrap = True
    set_text(tf, "Key Observations", font_size=16, bold=True, color=BLUE,
             space_after=Pt(14))

    add_para(tf, "Activity variables cluster together",
             font_size=14, bold=True, space_after=Pt(4))
    add_para(tf, "Steps, active minutes, and calories are strongly correlated "
             "with each other \u2014 they measure the same underlying behavior.",
             font_size=12, color=DARK_GRAY, space_after=Pt(14))

    add_para(tf, "Sleep is largely independent",
             font_size=14, bold=True, space_after=Pt(4))
    add_para(tf, "Sleep duration shows near-zero correlations with all "
             "activity variables. This explains why H1 and H2 were "
             "not significant.",
             font_size=12, color=DARK_GRAY, space_after=Pt(14))

    add_para(tf, "Sedentary time \u2260 low activity",
             font_size=14, bold=True, space_after=Pt(4))
    add_para(tf, "Some people are both highly active AND highly sedentary "
             "\u2014 the \u201cactive couch potato\u201d phenomenon. These are "
             "independent behavioral dimensions.",
             font_size=12, color=DARK_GRAY, space_after=Pt(14))

    add_para(tf, "Heart rate stands alone",
             font_size=14, bold=True, space_after=Pt(4))
    add_para(tf, "Resting HR shows no strong day-to-day correlation with "
             "either sleep or activity in consumer wearable data.",
             font_size=12, color=DARK_GRAY, space_after=Pt(0))

    add_footer(slide)


def slide_09_consistency(prs):
    """Sleep consistency analysis."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "Beyond Averages: Sleep Consistency",
                    "A cutting-edge research angle")

    # Figure - wide (5961x1540, ~3.87:1)
    add_image_fitted(slide, str(FIGS["consistency"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(12.0), Inches(3.2))

    # Bottom text
    bottom_y = CONTENT_TOP + Inches(3.5)

    # Left box
    add_rounded_box(slide, MARGIN, bottom_y, Inches(5.8), Inches(2.0),
                    LIGHT_BLUE_BG)
    txt1 = add_textbox(slide, MARGIN + Inches(0.2), bottom_y + Inches(0.1),
                       Inches(5.4), Inches(1.8))
    tf = txt1.text_frame
    tf.word_wrap = True
    set_text(tf, "What I Found", font_size=14, bold=True, color=BLUE,
             space_after=Pt(8))
    add_para(tf,
        "Sleep regularity varies enormously between individuals. Some people "
        "vary by less than 30 minutes night-to-night; others vary by 2+ hours. "
        "This isn\u2019t captured by group averages.",
        font_size=12, space_after=Pt(0))

    # Right box
    add_rounded_box(slide, Inches(6.9), bottom_y, Inches(5.8), Inches(2.0),
                    LIGHT_BLUE_BG)
    txt2 = add_textbox(slide, Inches(7.1), bottom_y + Inches(0.1),
                       Inches(5.4), Inches(1.8))
    tf2 = txt2.text_frame
    tf2.word_wrap = True
    set_text(tf2, "Why It Matters", font_size=14, bold=True, color=BLUE,
             space_after=Pt(8))
    add_para(tf2,
        "Windred et al. (2024): sleep regularity is a stronger predictor "
        "of mortality risk than sleep duration. Huang et al. (2020): each "
        "1-hour increase in sleep variability raises cardiovascular "
        "risk by up to 27%.",
        font_size=12, space_after=Pt(0))

    add_footer(slide)


def slide_10_individual(prs):
    """Individual differences and Simpson's Paradox."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "The Biggest Surprise: Individual Differences",
                    "Simpson\u2019s Paradox and within-person analysis")

    # Left figure: Simpson's Paradox (4162x1542, ~2.7:1)
    add_image_fitted(slide, str(FIGS["simpsons"]),
                     MARGIN, CONTENT_TOP + Inches(0.1),
                     Inches(7.0), Inches(2.8))

    # Right figure: Recovery Dose-Response (2363x1462, ~1.62:1)
    add_image_fitted(slide, str(FIGS["recovery_dose"]),
                     Inches(7.6), CONTENT_TOP + Inches(0.1),
                     Inches(5.1), Inches(3.2))

    # Bottom insights
    bottom_y = CONTENT_TOP + Inches(3.4)

    # Left insight
    add_rounded_box(slide, MARGIN, bottom_y, Inches(5.8), Inches(2.1),
                    LIGHT_CORAL_BG)
    txt1 = add_textbox(slide, MARGIN + Inches(0.2), bottom_y + Inches(0.1),
                       Inches(5.4), Inches(1.9))
    tf = txt1.text_frame
    tf.word_wrap = True
    set_text(tf, "Simpson\u2019s Paradox", font_size=14, bold=True, color=CORAL,
             space_after=Pt(8))
    add_para(tf,
        "The group-level correlation between activity and sleep points in "
        "one direction, but individual-level correlations point in the "
        "opposite direction for many people. The group average hides "
        "individual reality.",
        font_size=12, space_after=Pt(0))

    # Right insight
    add_rounded_box(slide, Inches(6.9), bottom_y, Inches(5.8), Inches(2.1),
                    LIGHT_BLUE_BG)
    txt2 = add_textbox(slide, Inches(7.1), bottom_y + Inches(0.1),
                       Inches(5.4), Inches(1.9))
    tf2 = txt2.text_frame
    tf2.word_wrap = True
    set_text(tf2, "Recovery Analysis", font_size=14, bold=True, color=BLUE,
             space_after=Pt(8))
    add_para(tf2,
        "After high-activity days, people don\u2019t consistently sleep "
        "more. The \u201ccompensatory rest\u201d hypothesis is not supported "
        "by within-person analysis. Day-to-day relationships are weak and "
        "inconsistent (Atoui et al., 2021).",
        font_size=12, space_after=Pt(0))

    add_footer(slide)


def slide_11_discussion(prs):
    """What this means - three discoveries."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "What This Means")

    y = CONTENT_TOP + Inches(0.1)
    box_w = Inches(3.9)
    box_h = Inches(3.6)

    # Discovery 1 - green
    add_rounded_box(slide, MARGIN, y, box_w, box_h, LIGHT_GREEN_BG)
    d1 = add_textbox(slide, MARGIN + Inches(0.2), y + Inches(0.15),
                     box_w - Inches(0.4), box_h - Inches(0.3))
    tf1 = d1.text_frame
    tf1.word_wrap = True
    set_text(tf1, "Discovery 1", font_size=12, color=DARK_GRAY,
             space_after=Pt(4))
    add_para(tf1, "Weekend Sleep Recovery Is Real",
             font_size=16, bold=True, color=RGBColor(0x2E, 0x7D, 0x32),
             space_after=Pt(10))
    add_para(tf1,
        "+54 minutes on weekends (p = 0.003). Consistent with \u201csocial "
        "jet lag\u201d research. Our social schedules force us into patterns "
        "that don\u2019t match our biology, and weekends are when we recover.",
        font_size=12, space_after=Pt(0))

    # Discovery 2 - coral
    x2 = MARGIN + box_w + Inches(0.2)
    add_rounded_box(slide, x2, y, box_w, box_h, LIGHT_CORAL_BG)
    d2 = add_textbox(slide, x2 + Inches(0.2), y + Inches(0.15),
                     box_w - Inches(0.4), box_h - Inches(0.3))
    tf2 = d2.text_frame
    tf2.word_wrap = True
    set_text(tf2, "Discovery 2", font_size=12, color=DARK_GRAY,
             space_after=Pt(4))
    add_para(tf2, "Health Assumptions Don\u2019t Hold",
             font_size=16, bold=True, color=CORAL, space_after=Pt(10))
    add_para(tf2,
        "Neither the exercise\u2192sleep nor sleep\u2192heart rate connection "
        "was significant. Effect sizes were negligible (d < 0.3). Even "
        "meta-analyses of 66 studies find only small effects (Kredlow, 2015). "
        "Health apps are making recommendations based on assumptions my "
        "data didn\u2019t support.",
        font_size=12, space_after=Pt(0))

    # Discovery 3 - blue
    x3 = x2 + box_w + Inches(0.2)
    add_rounded_box(slide, x3, y, box_w, box_h, LIGHT_BLUE_BG)
    d3 = add_textbox(slide, x3 + Inches(0.2), y + Inches(0.15),
                     box_w - Inches(0.4), box_h - Inches(0.3))
    tf3 = d3.text_frame
    tf3.word_wrap = True
    set_text(tf3, "Discovery 3", font_size=12, color=DARK_GRAY,
             space_after=Pt(4))
    add_para(tf3, "Individual Differences Dominate",
             font_size=16, bold=True, color=BLUE, space_after=Pt(10))
    add_para(tf3,
        "Activity\u2013sleep relationships reversed direction across "
        "individuals (Simpson\u2019s Paradox). Some people slept more after "
        "active days; others slept less. One-size-fits-all health advice "
        "is wrong for many people. Personalized models are needed.",
        font_size=12, space_after=Pt(0))

    # Bottom quote
    quote_y = y + box_h + Inches(0.3)
    quote = add_textbox(slide, Inches(1.5), quote_y, Inches(10.3), Inches(0.8))
    tf4 = quote.text_frame
    tf4.word_wrap = True
    set_text(tf4,
        "\u201cMy null results align with meta-analyses of 66+ studies. "
        "The difference is that I\u2019m testing these assumptions specifically "
        "with consumer wearable data \u2014 the kind health apps use to make "
        "recommendations to real people.\u201d",
        font_size=13, bold=False, color=DARK_GRAY,
        alignment=PP_ALIGN.CENTER, space_after=Pt(0))

    add_footer(slide)


def slide_12_conclusion(prs):
    """Conclusions, limitations, and future directions."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_slide_title(slide, "Conclusions and Next Steps")

    y = CONTENT_TOP + Inches(0.1)

    # Left column - Limitations
    add_rounded_box(slide, MARGIN, y, Inches(5.8), Inches(0.45),
                    CORAL, "Limitations", font_size=14, text_color=WHITE,
                    bold=True, alignment=PP_ALIGN.CENTER)

    lim = add_textbox(slide, MARGIN + Inches(0.2), y + Inches(0.6),
                      Inches(5.4), Inches(3.5))
    tf = lim.text_frame
    tf.word_wrap = True
    set_text(tf, "\u2022  Sample: 35 adults, only 12\u201315 with heart rate data",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  Public dataset \u2014 no demographics (age, sex, "
             "health conditions, medications)",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  Fitbit accuracy: overestimates sleep by 7\u201367 min "
             "(Haghayegh et al., 2019)",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  2016 data from older Fitbit models (no SpO\u2082, "
             "no HRV)",
             font_size=13, space_after=Pt(8))
    add_para(tf, "\u2022  Cross-sectional design \u2014 cannot prove causation",
             font_size=13, space_after=Pt(0))

    # Right column - Future Directions
    add_rounded_box(slide, Inches(7.0), y, Inches(5.8), Inches(0.45),
                    GREEN, "Future Directions", font_size=14, text_color=WHITE,
                    bold=True, alignment=PP_ALIGN.CENTER)

    fut = add_textbox(slide, Inches(7.2), y + Inches(0.6),
                      Inches(5.4), Inches(3.5))
    tf2 = fut.text_frame
    tf2.word_wrap = True
    set_text(tf2, "\u2022  Collect my own data with known demographics "
             "and newer sensors (SpO\u2082, HRV)",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Focus on sleep CONSISTENCY as the primary "
             "outcome (not just duration)",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Build personalized models: for WHICH people "
             "does exercise help sleep?",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Add a controlled intervention: increase activity "
             "for 2 weeks, measure within-person sleep change",
             font_size=13, space_after=Pt(8))
    add_para(tf2, "\u2022  Use longer monitoring period (3\u20136 months) "
             "for better statistical power",
             font_size=13, space_after=Pt(0))

    # Bottom closing quote
    quote_y = y + Inches(4.4)
    add_rounded_box(slide, Inches(1.5), quote_y, Inches(10.3), Inches(1.0),
                    LIGHT_BLUE_BG)
    quote = add_textbox(slide, Inches(1.7), quote_y + Inches(0.1),
                        Inches(9.9), Inches(0.8))
    tf3 = quote.text_frame
    tf3.word_wrap = True
    set_text(tf3,
        "Science isn\u2019t about confirming what we expect. It\u2019s about "
        "testing ideas honestly and learning from whatever the data shows "
        "\u2014 including when it shows that our assumptions were wrong.",
        font_size=14, bold=True, color=CHARCOAL,
        alignment=PP_ALIGN.CENTER, space_after=Pt(0))

    add_footer(slide)


# ── Main ─────────────────────────────────────────────────────────────────

def main():
    # Verify all figures exist
    missing = [k for k, v in FIGS.items() if not v.exists()]
    if missing:
        print(f"WARNING: Missing figures: {missing}")
        print("Run the analysis notebooks first to generate all figures.")
        return

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_01_title(prs)
    slide_02_question(prs)
    slide_03_methods(prs)
    slide_04_hypotheses(prs)
    slide_05_h1(prs)
    slide_06_h2(prs)
    slide_07_h3(prs)
    slide_08_correlation(prs)
    slide_09_consistency(prs)
    slide_10_individual(prs)
    slide_11_discussion(prs)
    slide_12_conclusion(prs)

    prs.save(str(OUTPUT))
    print(f"Created {OUTPUT}")
    print(f"Slides: {len(prs.slides)}")
    print(f"Size: {prs.slide_width / 914400:.1f} x {prs.slide_height / 914400:.1f} inches")
    print()
    print("To convert to PDF:")
    print(f"  libreoffice --headless --convert-to pdf '{OUTPUT}'")
    print("  -- or open in Keynote and export to PDF")


if __name__ == "__main__":
    main()
