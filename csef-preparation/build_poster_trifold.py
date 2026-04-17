"""
Build tri-fold science fair poster (48 x 36 inch, landscape).

Panel layout respects tri-fold creases:
  Left panel:   0-12"   (Abstract, Intro, Methods, Hypotheses, Key Stats)
  Center panel: 12-36"  (Title + Results + Extended Analyses)
  Right panel:  36-48"  (Discussion, Implications, Limitations, Conclusions, Refs)

Usage:
    python build_poster_trifold.py

Output:
    Science_Fair_Poster_TriFold.pptx
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

# ── Paths ────────────────────────────────────────────────────────────────
BASE = Path(__file__).parent
FIGS = {
    "h1_groups": BASE / "enhanced_stats" / "H1_Enhanced_Groups.png",
    "h2": BASE / "enhanced_stats" / "H2_Enhanced.png",
    "h3": BASE / "enhanced_stats" / "H3_Enhanced.png",
    "heatmap": BASE / "correlation" / "Correlation_Heatmap.png",
    "weekly_combined": BASE / "day_of_week" / "Weekly_Combined_Profile.png",
    "consistency": BASE / "sleep_consistency" / "Sleep_Consistency_Comparison.png",
    "simpsons": BASE / "individual" / "Individual_Simpsons_Paradox.png",
    "recovery": BASE / "recovery" / "Recovery_DoseResponse.png",
}
OUTPUT = BASE / "Science_Fair_Poster_TriFold.pptx"

# ── Poster dimensions ────────────────────────────────────────────────────
PW = Inches(48)
PH = Inches(36)

CREASE_1 = Inches(12)
CREASE_2 = Inches(36)

PAD = Inches(0.3)

L_LEFT = PAD
L_WIDTH = CREASE_1 - 2 * PAD

C_LEFT = CREASE_1 + PAD
C_WIDTH = CREASE_2 - CREASE_1 - 2 * PAD

R_LEFT = CREASE_2 + PAD
R_WIDTH = PW - CREASE_2 - 2 * PAD

# ── Typography ───────────────────────────────────────────────────────────
FONT = "Calibri"
TITLE_PT = 88
SUBTITLE_PT = 34
AUTHOR_PT = 26
SECTION_PT = 32
SECTION_H = Inches(0.65)
BODY_PT = 22           # Slightly reduced from 24 to fit all content
STAT_PT = 22
HYPO_PT = 22
LIT_PT = 18
CAPTION_PT = 16
ATTRIB_PT = 14
REF_PT = 15
TABLE_PT = 18

# ── Colors ───────────────────────────────────────────────────────────────
BLUE = RGBColor(0x1A, 0x56, 0x9E)
LIGHT_BLUE = RGBColor(0x4A, 0x90, 0xE2)
CHARCOAL = RGBColor(0x2D, 0x34, 0x36)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY = RGBColor(0x55, 0x55, 0x55)
MED_GRAY = RGBColor(0x99, 0x99, 0x99)
GREEN_DARK = RGBColor(0x2E, 0x7D, 0x32)
CORAL = RGBColor(0xE5, 0x3E, 0x3E)
GREEN_BG = RGBColor(0xE8, 0xF5, 0xE9)
CORAL_BG = RGBColor(0xFD, 0xED, 0xED)
BLUE_BG = RGBColor(0xEB, 0xF3, 0xFC)
GOLD_BG = RGBColor(0xFF, 0xF8, 0xE1)
AMBER = RGBColor(0xF5, 0xA6, 0x23)
POSTER_BG = RGBColor(0xFA, 0xFA, 0xFA)
LIMIT_BG = RGBColor(0xFE, 0xF3, 0xE2)
CREASE_COLOR = RGBColor(0xE0, 0xE0, 0xE0)
TABLE_HEADER_BG = RGBColor(0x2C, 0x3E, 0x50)
TABLE_ROW_ALT = RGBColor(0xF0, 0xF4, 0xF8)
IMPLICATIONS_BG = RGBColor(0xE3, 0xF2, 0xFD)


# ── Helpers ──────────────────────────────────────────────────────────────

def add_image_fitted(slide, path, left, top, max_w, max_h):
    img = Image.open(path)
    w, h = img.size
    scale = min(max_w / w, max_h / h)
    fw, fh = int(w * scale), int(h * scale)
    ox = (max_w - fw) // 2
    return slide.shapes.add_picture(str(path), left + ox, top, fw, fh)


def add_rect(slide, left, top, w, h, fill, border=None, radius=0.02):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                   left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if border:
        shape.line.color.rgb = border
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    shape.adjustments[0] = radius
    return shape


def add_section(slide, left, y, width, text, color=BLUE):
    shape = add_rect(slide, left, y, width, SECTION_H, color, radius=0.04)
    tf = shape.text_frame
    tf.margin_left = Inches(0.2)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(SECTION_PT)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.font.name = FONT


def add_text(slide, left, top, width, height, paragraphs,
             font_size=BODY_PT, spacing=1.1, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(paragraphs):
        if isinstance(item, str) and item == "":
            text, bold, fs, color = "", False, 6, CHARCOAL
        elif isinstance(item, str):
            text, bold, fs, color = item, False, font_size, CHARCOAL
        else:
            text = item[0]
            bold = item[1] if len(item) > 1 else False
            fs = item[2] if len(item) > 2 else font_size
            color = item[3] if len(item) > 3 else CHARCOAL

        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = Pt(fs)
        p.font.bold = bold
        p.font.color.rgb = color
        p.font.name = FONT
        p.space_after = Pt(3)
        p.line_spacing = spacing
        p.alignment = align

    return txBox


def add_attrib(slide, left, top, width):
    txBox = slide.shapes.add_textbox(left, top, width, Inches(0.22))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "Graph created by Finalist using Python/matplotlib"
    p.font.size = Pt(ATTRIB_PT)
    p.font.color.rgb = MED_GRAY
    p.font.name = FONT
    p.font.italic = True
    p.space_after = Pt(0)


def add_crease_line(slide, x):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, x - Pt(0.5), 0, Pt(1), PH
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CREASE_COLOR
    shape.line.fill.background()


def add_table_row(slide, left, top, col_widths, height, cells, font_size,
                  bg_color, text_color=CHARCOAL, bold=False):
    x = left
    for i, cell_text in enumerate(cells):
        cw = col_widths[i]
        box = add_rect(slide, x, top, cw, height, bg_color, radius=0.0)
        box.line.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)
        box.line.width = Pt(0.5)
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.06)
        tf.margin_right = Inches(0.06)
        tf.margin_top = Pt(2)
        tf.margin_bottom = Pt(2)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.text = cell_text
        p.font.size = Pt(font_size)
        p.font.bold = bold
        p.font.color.rgb = text_color
        p.font.name = FONT
        p.alignment = PP_ALIGN.CENTER
        x += cw


# ── Build the poster ─────────────────────────────────────────────────────

def build():
    prs = Presentation()
    prs.slide_width = PW
    prs.slide_height = PH
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    inset = Inches(0.12)
    gap = Inches(0.08)  # standard gap between elements

    # ── Background ───────────────────────────────────────────────
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, PW, PH)
    bg.fill.solid()
    bg.fill.fore_color.rgb = POSTER_BG
    bg.line.fill.background()

    add_crease_line(slide, CREASE_1)
    add_crease_line(slide, CREASE_2)

    # ── Title bar ────────────────────────────────────────────────
    # 88pt title wraps to 2 lines (~2.3"), subtitle ~0.5", author ~0.4"
    TITLE_H = Inches(3.3)
    title_bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, PW, TITLE_H
    )
    title_bar.fill.solid()
    title_bar.fill.fore_color.rgb = BLUE
    title_bar.line.fill.background()

    acc = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, TITLE_H, PW, Inches(0.05)
    )
    acc.fill.solid()
    acc.fill.fore_color.rgb = LIGHT_BLUE
    acc.line.fill.background()

    # Title (2 lines at 88pt needs ~2.3")
    txTitle = slide.shapes.add_textbox(CREASE_1 + Inches(0.5), Inches(0.15),
                                       Inches(23), Inches(2.3))
    tf = txTitle.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Do Popular Health Assumptions Survive Real Data?"
    p.font.size = Pt(TITLE_PT)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.font.name = FONT
    p.alignment = PP_ALIGN.CENTER

    # Subtitle (separate text box below title)
    txSub = slide.shapes.add_textbox(CREASE_1 + Inches(0.5), Inches(2.35),
                                     Inches(23), Inches(0.5))
    tfSub = txSub.text_frame
    tfSub.word_wrap = True
    pSub = tfSub.paragraphs[0]
    pSub.text = ("Testing Sleep, Activity, and Heart Rate Relationships "
                 "Using Fitbit Wearable Data")
    pSub.font.size = Pt(SUBTITLE_PT)
    pSub.font.color.rgb = RGBColor(0xB0, 0xD4, 0xF5)
    pSub.font.name = FONT
    pSub.alignment = PP_ALIGN.CENTER

    # Author line
    auth = slide.shapes.add_textbox(CREASE_1 + Inches(0.5), Inches(2.8),
                                    Inches(23), Inches(0.4))
    tf2 = auth.text_frame
    p3 = tf2.paragraphs[0]
    p3.text = ("Anna Antohe  \u2022  8th Grade  \u2022  Challenge School  "
               "\u2022  Junior Medicine & Health Sciences")
    p3.font.size = Pt(AUTHOR_PT)
    p3.font.color.rgb = RGBColor(0x90, 0xBE, 0xE0)
    p3.font.name = FONT
    p3.alignment = PP_ALIGN.CENTER

    CT = TITLE_H + Inches(0.15)
    FOOTER_Y = PH - Inches(0.2)
    # Available content height per panel
    AVAIL = (FOOTER_Y - CT) / 914400  # in inches

    # ════════════════════════════════════════════════════════════════
    # LEFT PANEL (0" to 12")
    # Total available: ~33"
    # Budget: Abstract 5.5 + Intro 5.5 + Methods 5.8 + Hypo 5.5
    #         + Table 3.0 + gaps/headers ~7.5 = ~32.8
    # ════════════════════════════════════════════════════════════════
    y = CT

    # -- Abstract (trimmed for space) --
    add_section(slide, L_LEFT, y, L_WIDTH, "Abstract")
    y += SECTION_H + gap
    add_text(slide, L_LEFT + inset, y,
             L_WIDTH - 2 * inset, Inches(4.9), [
        ("Fitness trackers are worn by millions who "
         "receive health advice based on assumed "
         "relationships between activity, sleep, and "
         "heart rate. This project tested three such "
         "assumptions using real Fitbit data from "
         "35 adults over two months.",
         False, BODY_PT),
        "",
        ("H1: 7+ hours of sleep produces lower "
         "next-day resting heart rate. Not supported "
         "(p = 0.66, d = 0.10).",
         False, BODY_PT),
        ("H2: Meeting the WHO 150-min activity "
         "guideline leads to longer sleep. Not "
         "supported (p = 0.18, d = 0.27).",
         False, BODY_PT),
        ("H3: People sleep longer on weekends. "
         "Supported (p = 0.003, d = 0.23, +54 min).",
         False, BODY_PT),
        "",
        ("Individual differences dominated group "
         "patterns (Simpson\u2019s Paradox). Common "
         "health assumptions do not always hold in "
         "consumer wearable data.",
         False, BODY_PT),
    ], spacing=1.05)
    y += Inches(5.0)

    # -- Introduction --
    add_section(slide, L_LEFT, y, L_WIDTH, "Introduction")
    y += SECTION_H + gap
    add_text(slide, L_LEFT + inset, y,
             L_WIDTH - 2 * inset, Inches(5.4), [
        ("\u2022 Millions wear fitness trackers and "
         "receive health advice based on assumed "
         "links between activity, sleep, and "
         "heart rate", False, BODY_PT),
        ("\u2022 I tested 3 popular health beliefs "
         "using real Fitbit data from 35 adults "
         "over two months", False, BODY_PT),
        ("\u2022 Only 1 of 3 was supported. The "
         "unsupported results became the most "
         "important discovery", False, BODY_PT),
        "",
        ("Published Research:", True, BODY_PT),
        ("\u2022 Kredlow et al. (2015): Meta-analysis "
         "of 66 studies, exercise has only small "
         "effects on sleep",
         False, LIT_PT, DARK_GRAY),
        ("\u2022 Zhao et al. (2023): Activity \u2192 "
         "sleep NOT significant across 11 RCTs",
         False, LIT_PT, DARK_GRAY),
        ("\u2022 Windred et al. (2024): Sleep "
         "regularity predicts mortality better "
         "than duration",
         False, LIT_PT, DARK_GRAY),
        ("\u2022 Wittmann et al. (2006): Coined "
         "\u201csocial jet lag\u201d concept",
         False, LIT_PT, DARK_GRAY),
    ], spacing=1.08)
    y += Inches(5.2)

    # -- Materials & Methods --
    add_section(slide, L_LEFT, y, L_WIDTH, "Materials & Methods")
    y += SECTION_H + gap
    add_text(slide, L_LEFT + inset, y,
             L_WIDTH - 2 * inset, Inches(5.7), [
        ("Dataset:", True, BODY_PT),
        ("\u2022 35 Fitbit users, March\u2013May 2016 "
         "(Brinton et al., 2017)", False, BODY_PT),
        ("\u2022 Activity: 35 | Sleep: 24 | "
         "Heart rate: 15 participants", False, BODY_PT),
        ("\u2022 Public, de-identified data "
         "(no IRB required)", False, BODY_PT),
        "",
        ("Statistical Methods:", True, BODY_PT),
        ("\u2022 Welch\u2019s t-tests with Cohen\u2019s d "
         "and 95% confidence intervals", False, BODY_PT),
        ("\u2022 Pearson correlations with significance "
         "testing", False, BODY_PT),
        ("\u2022 Dose-response regression (R\u00b2)",
         False, BODY_PT),
        ("\u2022 ANOVA for multi-group comparisons",
         False, BODY_PT),
        ("\u2022 Within-person paired designs",
         False, BODY_PT),
        ("\u2022 Partial correlation for confounding "
         "control", False, BODY_PT),
        "",
        ("Tools: Python, pandas, matplotlib, seaborn, "
         "scipy", False, LIT_PT, DARK_GRAY),
    ], spacing=1.05)
    y += Inches(5.5)

    # -- Hypotheses --
    add_section(slide, L_LEFT, y, L_WIDTH, "Hypotheses")
    y += SECTION_H + gap

    box_h = Inches(1.3)

    # H1
    add_rect(slide, L_LEFT, y, L_WIDTH, box_h, CORAL_BG)
    add_text(slide, L_LEFT + inset, y + Inches(0.05),
             L_WIDTH - 2 * inset, box_h - Inches(0.1), [
        ("H1: Sleep \u2192 Resting Heart Rate",
         True, HYPO_PT),
        ("More sleep (\u22657h) produces lower "
         "next-day resting heart rate", False, LIT_PT),
        ("\u2192 NOT SUPPORTED", True, HYPO_PT, CORAL),
    ], spacing=1.05)
    y += box_h + Inches(0.08)

    # H2
    add_rect(slide, L_LEFT, y, L_WIDTH, box_h, CORAL_BG)
    add_text(slide, L_LEFT + inset, y + Inches(0.05),
             L_WIDTH - 2 * inset, box_h - Inches(0.1), [
        ("H2: Activity \u2192 Sleep Duration",
         True, HYPO_PT),
        ("Meeting WHO 150-min guideline leads "
         "to longer sleep", False, LIT_PT),
        ("\u2192 NOT SUPPORTED", True, HYPO_PT, CORAL),
    ], spacing=1.05)
    y += box_h + Inches(0.08)

    # H3
    add_rect(slide, L_LEFT, y, L_WIDTH, box_h, GREEN_BG)
    add_text(slide, L_LEFT + inset, y + Inches(0.05),
             L_WIDTH - 2 * inset, box_h - Inches(0.1), [
        ("H3: Weekend vs. Weekday Sleep",
         True, HYPO_PT),
        ("People sleep longer on weekends",
         False, LIT_PT),
        ("\u2192 SUPPORTED (p = 0.003, +54 min)",
         True, HYPO_PT, GREEN_DARK),
    ], spacing=1.05)
    y += box_h + Inches(0.15)

    # -- Results at a Glance (table) --
    add_section(slide, L_LEFT, y, L_WIDTH, "Results at a Glance")
    y += SECTION_H + gap

    row_h = Inches(0.45)
    col_widths = [Inches(3.5), Inches(2.2), Inches(2.4), Inches(3.3)]

    add_table_row(slide, L_LEFT, y, col_widths, row_h,
                  ["Hypothesis", "p-value", "Cohen\u2019s d", "Result"],
                  TABLE_PT, TABLE_HEADER_BG, WHITE, bold=True)
    y += row_h
    add_table_row(slide, L_LEFT, y, col_widths, row_h,
                  ["H1: Sleep\u2192RHR", "0.66", "0.10", "Not supported"],
                  TABLE_PT, WHITE, CHARCOAL)
    y += row_h
    add_table_row(slide, L_LEFT, y, col_widths, row_h,
                  ["H2: Activity\u2192Sleep", "0.18", "0.27", "Not supported"],
                  TABLE_PT, TABLE_ROW_ALT, CHARCOAL)
    y += row_h
    add_table_row(slide, L_LEFT, y, col_widths, row_h,
                  ["H3: Weekend", "0.003*", "0.23", "Supported"],
                  TABLE_PT, WHITE, GREEN_DARK, bold=True)
    y += row_h + Inches(0.05)

    add_text(slide, L_LEFT, y, L_WIDTH, Inches(0.3), [
        ("* Significant at \u03b1 = 0.05 (set a priori)",
         False, ATTRIB_PT, DARK_GRAY),
    ])

    # ════════════════════════════════════════════════════════════════
    # CENTER PANEL (12" to 36")
    # ════════════════════════════════════════════════════════════════
    y = CT
    half_w = (C_WIDTH - Inches(0.3)) // 2
    h2_left = C_LEFT + half_w + Inches(0.3)

    # -- Results header --
    add_section(slide, C_LEFT, y, C_WIDTH,
                "Results: Three Hypotheses Tested")
    y += SECTION_H + gap

    # H1 (left) + H2 (right)
    add_text(slide, C_LEFT, y, half_w, Inches(0.7), [
        ("H1: Sleep vs. Heart Rate", True, STAT_PT + 2),
        ("p = 0.66 | d = 0.10 (negligible)",
         False, STAT_PT, DARK_GRAY),
    ])
    add_text(slide, h2_left, y, half_w, Inches(0.7), [
        ("H2: Activity vs. Sleep", True, STAT_PT + 2),
        ("p = 0.18 | d = 0.27 (small)",
         False, STAT_PT, DARK_GRAY),
    ])
    y += Inches(0.75)

    fig_h = Inches(5.5)
    add_image_fitted(slide, str(FIGS["h1_groups"]),
                     C_LEFT, y, half_w, fig_h)
    add_image_fitted(slide, str(FIGS["h2"]),
                     h2_left, y, half_w, fig_h)
    y += fig_h + Inches(0.02)
    add_attrib(slide, C_LEFT, y, half_w)
    add_attrib(slide, h2_left, y, half_w)
    y += Inches(0.3)

    # H3 row
    add_text(slide, C_LEFT, y, C_WIDTH, Inches(0.7), [
        ("H3: Weekend vs. Weekday \u2014 Social Jet Lag "
         "Confirmed", True, STAT_PT + 2),
        ("p = 0.003 | d = 0.23 | +54 min weekends | "
         "Activity unchanged (p = 0.81)",
         False, STAT_PT, GREEN_DARK),
    ])
    y += Inches(0.75)

    fig_h3 = Inches(5.0)
    add_image_fitted(slide, str(FIGS["h3"]),
                     C_LEFT, y, half_w, fig_h3)
    add_image_fitted(slide, str(FIGS["weekly_combined"]),
                     h2_left, y, half_w, fig_h3)
    y += fig_h3 + Inches(0.02)
    add_attrib(slide, C_LEFT, y, half_w)
    add_attrib(slide, h2_left, y, half_w)
    y += Inches(0.35)

    # -- Extended Analyses --
    add_section(slide, C_LEFT, y, C_WIDTH, "Extended Analyses")
    y += SECTION_H + gap

    # 3 columns
    ext_w = (C_WIDTH - Inches(0.5)) // 3
    ext2_left = C_LEFT + ext_w + Inches(0.25)
    ext3_left = ext2_left + ext_w + Inches(0.25)

    # Col 1: Heatmap
    add_text(slide, C_LEFT, y, ext_w, Inches(0.35), [
        ("Correlation Matrix", True, STAT_PT),
    ])
    hm_h = Inches(6.8)
    add_image_fitted(slide, str(FIGS["heatmap"]),
                     C_LEFT, y + Inches(0.4), ext_w, hm_h)
    add_attrib(slide, C_LEFT, y + Inches(0.4) + hm_h + Inches(0.02), ext_w)
    add_text(slide, C_LEFT, y + Inches(0.4) + hm_h + Inches(0.25),
             ext_w, Inches(0.5), [
        ("Sleep shows near-zero correlations with "
         "activity. They are largely independent.",
         False, CAPTION_PT, DARK_GRAY),
    ])

    # Col 2: Consistency (top) + Simpson's (bottom)
    add_text(slide, ext2_left, y, ext_w, Inches(0.35), [
        ("Sleep Consistency", True, STAT_PT),
    ])
    con_h = Inches(3.2)
    add_image_fitted(slide, str(FIGS["consistency"]),
                     ext2_left, y + Inches(0.4), ext_w, con_h)
    add_attrib(slide, ext2_left,
               y + Inches(0.4) + con_h + Inches(0.02), ext_w)

    simp_y = y + Inches(0.4) + con_h + Inches(0.3)
    add_text(slide, ext2_left, simp_y, ext_w, Inches(0.35), [
        ("Simpson\u2019s Paradox", True, STAT_PT),
    ])
    simp_h = Inches(3.2)
    add_image_fitted(slide, str(FIGS["simpsons"]),
                     ext2_left, simp_y + Inches(0.35), ext_w, simp_h)
    add_attrib(slide, ext2_left,
               simp_y + Inches(0.35) + simp_h + Inches(0.02), ext_w)

    # Col 3: Recovery (top) + Key Findings (bottom)
    add_text(slide, ext3_left, y, ext_w, Inches(0.35), [
        ("Recovery Analysis", True, STAT_PT),
    ])
    rec_h = Inches(3.2)
    add_image_fitted(slide, str(FIGS["recovery"]),
                     ext3_left, y + Inches(0.4), ext_w, rec_h)
    add_attrib(slide, ext3_left,
               y + Inches(0.4) + rec_h + Inches(0.02), ext_w)

    findings_y = y + Inches(0.4) + rec_h + Inches(0.35)
    add_rect(slide, ext3_left, findings_y,
             ext_w, Inches(3.8), BLUE_BG)
    add_text(slide, ext3_left + inset, findings_y + Inches(0.1),
             ext_w - 2 * inset, Inches(3.6), [
        ("Key Extended Findings:",
         True, BODY_PT, BLUE),
        "",
        ("\u2022 Sleep and activity are largely "
         "independent (r \u2248 0)",
         False, BODY_PT - 2),
        ("\u2022 Sleep consistency varies enormously "
         "between individuals",
         False, BODY_PT - 2),
        ("\u2022 Activity\u2013sleep direction "
         "reverses across people "
         "(Simpson\u2019s Paradox)",
         False, BODY_PT - 2),
        ("\u2022 No compensatory sleep after "
         "high-activity days",
         False, BODY_PT - 2),
    ], spacing=1.08)

    # ════════════════════════════════════════════════════════════════
    # RIGHT PANEL (36" to 48")
    # Budget: Discussion 8.5 + Implications 3.5 + Limitations 3.0
    #         + Conclusion 4.5 + Refs 4.0 + headers/gaps ~6 = ~29.5
    # ════════════════════════════════════════════════════════════════
    y = CT

    # -- Discussion --
    add_section(slide, R_LEFT, y, R_WIDTH, "Discussion")
    y += SECTION_H + gap

    disc_h = Inches(2.5)

    # Discovery 1
    add_rect(slide, R_LEFT, y, R_WIDTH, disc_h, GREEN_BG)
    add_text(slide, R_LEFT + inset, y + Inches(0.08),
             R_WIDTH - 2 * inset, disc_h - Inches(0.15), [
        ("Discovery 1: Weekend Sleep Recovery Is "
         "Real", True, BODY_PT, GREEN_DARK),
        ("+54 minutes on weekends (p = 0.003). "
         "Consistent with \u201csocial jet lag\u201d "
         "(Wittmann, 2006). Weekend activity "
         "was unchanged (p = 0.81), so extra "
         "sleep is not driven by less exercise.",
         False, BODY_PT),
    ], spacing=1.05)
    y += disc_h + Inches(0.1)

    # Discovery 2
    add_rect(slide, R_LEFT, y, R_WIDTH, disc_h, CORAL_BG)
    add_text(slide, R_LEFT + inset, y + Inches(0.08),
             R_WIDTH - 2 * inset, disc_h - Inches(0.15), [
        ("Discovery 2: Health Assumptions Don\u2019t "
         "Hold", True, BODY_PT, CORAL),
        ("Neither exercise\u2192sleep (p = 0.18) "
         "nor sleep\u2192heart rate (p = 0.66) was "
         "significant. Effect sizes were negligible "
         "to small. Meta-analyses confirm these "
         "effects are genuinely small "
         "(Kredlow et al., 2015).",
         False, BODY_PT),
    ], spacing=1.05)
    y += disc_h + Inches(0.1)

    # Discovery 3
    add_rect(slide, R_LEFT, y, R_WIDTH, disc_h, BLUE_BG)
    add_text(slide, R_LEFT + inset, y + Inches(0.08),
             R_WIDTH - 2 * inset, disc_h - Inches(0.15), [
        ("Discovery 3: Individual Differences "
         "Dominate", True, BODY_PT, LIGHT_BLUE),
        ("Activity\u2013sleep relationships reversed "
         "direction across individuals (Simpson\u2019s "
         "Paradox). The group average hides "
         "opposite individual patterns. "
         "One-size-fits-all advice does not work.",
         False, BODY_PT),
    ], spacing=1.05)
    y += disc_h + Inches(0.15)

    # -- Real-World Implications --
    add_section(slide, R_LEFT, y, R_WIDTH,
                "Real-World Implications")
    y += SECTION_H + gap
    impl_h = Inches(3.2)
    add_rect(slide, R_LEFT, y, R_WIDTH, impl_h, IMPLICATIONS_BG)
    add_text(slide, R_LEFT + inset, y + Inches(0.08),
             R_WIDTH - 2 * inset, impl_h - Inches(0.15), [
        ("\u2022 Fitness trackers give advice to "
         "millions based on these assumptions. If "
         "the data doesn\u2019t support the advice, "
         "users may be making decisions based on "
         "unreliable recommendations.",
         False, BODY_PT),
        "",
        ("\u2022 Personalized health guidance that "
         "learns individual patterns would be more "
         "effective than generic rules like "
         "\u201cexercise more to sleep better.\u201d",
         False, BODY_PT),
        "",
        ("\u2022 Null results protect us from false "
         "confidence. Reporting what did NOT work "
         "is just as valuable as reporting what did.",
         False, BODY_PT),
    ], spacing=1.05)
    y += impl_h + Inches(0.15)

    # -- Limitations --
    add_section(slide, R_LEFT, y, R_WIDTH, "Limitations")
    y += SECTION_H + gap
    lim_h = Inches(2.8)
    add_rect(slide, R_LEFT, y, R_WIDTH, lim_h, LIMIT_BG)
    add_text(slide, R_LEFT + inset, y + Inches(0.08),
             R_WIDTH - 2 * inset, lim_h - Inches(0.15), [
        ("\u2022 Secondary dataset (did not collect "
         "data myself)", False, BODY_PT),
        ("\u2022 Small samples for HR analyses "
         "(n = 12\u201315)", False, BODY_PT),
        ("\u2022 Fitbit overestimates sleep by "
         "7\u201367 min vs. polysomnography "
         "(Haghayegh, 2019)", False, BODY_PT),
        ("\u2022 Unknown participant demographics",
         False, BODY_PT),
        ("\u2022 Self-selection: Fitbit owners may "
         "already be health-conscious",
         False, BODY_PT),
    ], spacing=1.05)
    y += lim_h + Inches(0.15)

    # -- Conclusion & Future Directions --
    add_section(slide, R_LEFT, y, R_WIDTH,
                "Conclusion & Future Directions")
    y += SECTION_H + gap
    concl_h = Inches(4.2)
    add_text(slide, R_LEFT + inset, y,
             R_WIDTH - 2 * inset, concl_h, [
        ("Only 1 of 3 health assumptions survived "
         "real data. The unsupported results align "
         "with published meta-analyses and represent "
         "genuine scientific findings.",
         False, BODY_PT),
        "",
        ("Future Directions:", True, BODY_PT),
        ("\u2022 Collect own data with known "
         "demographics and newer sensors",
         False, BODY_PT),
        ("\u2022 Focus on sleep consistency as "
         "primary outcome", False, BODY_PT),
        ("\u2022 Build personalized models: for "
         "which people does exercise improve "
         "sleep?", False, BODY_PT),
        ("\u2022 Add controlled intervention design",
         False, BODY_PT),
        "",
        ("\u201cScience isn\u2019t about confirming "
         "what we expect. It\u2019s about testing "
         "ideas honestly and learning from "
         "whatever the data shows.\u201d",
         True, BODY_PT, DARK_GRAY),
    ], spacing=1.05)
    y += concl_h + Inches(0.1)

    # -- Acknowledgements & References --
    add_section(slide, R_LEFT, y, R_WIDTH,
                "Acknowledgements & References",
                color=DARK_GRAY)
    y += SECTION_H + gap
    add_text(slide, R_LEFT + inset, y,
             R_WIDTH - 2 * inset, Inches(0.7), [
        ("Thank you to Mr. Wiley and Mrs. Donnelly "
         "for their guidance, and to my dad for "
         "help with Python and data analysis.",
         False, CAPTION_PT + 2),
    ])
    y += Inches(0.75)

    refs = [
        "\u00c5kerstedt et al. (2019). Sleep duration "
        "& mortality. J Sleep Res.",
        "Atoui et al. (2021). Daily sleep-activity "
        "associations. Sleep Med Rev.",
        "Brinton et al. (2017). Wearable device "
        "datasets. JMIR Res Protoc.",
        "Falck et al. (2021). Athlete\u2019s sleep "
        "paradox. Br J Sports Med.",
        "Haghayegh et al. (2019). Fitbit sleep "
        "accuracy. J Med Internet Res.",
        "Huang et al. (2020). Sleep irregularity "
        "& CVD. JACC.",
        "Kredlow et al. (2015). Activity & sleep "
        "meta-analysis. J Behav Med.",
        "Perez et al. (2019). Smartwatch AF. NEJM.",
        "Phillips et al. (2017). Irregular sleep "
        "& academics. Sci Rep.",
        "Windred et al. (2024). Sleep regularity "
        "& mortality. Sleep.",
        "Wittmann et al. (2006). Social jetlag. "
        "Chronobiol Int.",
        "Zhao et al. (2023). Activity & sleep RCT "
        "meta-analysis. IJERPH.",
    ]
    add_text(slide, R_LEFT + inset, y,
             R_WIDTH - 2 * inset, Inches(4.0),
             [(r, False, REF_PT, DARK_GRAY) for r in refs],
             font_size=REF_PT, spacing=1.05)

    # ── Footer ───────────────────────────────────────────────────
    footer = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, FOOTER_Y, PW, Inches(0.2)
    )
    footer.fill.solid()
    footer.fill.fore_color.rgb = BLUE
    footer.line.fill.background()

    return prs


def main():
    missing = [k for k, v in FIGS.items() if not v.exists()]
    if missing:
        print(f"WARNING: Missing figures: {missing}")
        return

    prs = build()
    prs.save(str(OUTPUT))

    slide = prs.slides[0]
    attribs = sum(1 for s in slide.shapes
                  if s.has_text_frame and
                  "created by Finalist" in s.text_frame.text)

    print(f"Created: {OUTPUT}")
    print(f"Size: {prs.slide_width // 914400} x "
          f"{prs.slide_height // 914400} inches")
    print(f"Figures: {len(FIGS)} | Attributions: {attribs}")
    print(f"Body: {BODY_PT}pt | Sections: {SECTION_PT}pt | "
          f"Title: {TITLE_PT}pt | Refs: {REF_PT}pt")


if __name__ == "__main__":
    main()
