"""
Shared visualization style for all CSEF notebooks.

I wanted all my figures to look consistent and professional, so I created
this module with my color palette and formatting settings. Every notebook
imports this so the charts match each other.

Usage:
    import plot_style
    plot_style.apply()  # call once at the top of each notebook
"""

import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns

# ── My color palette ──────────────────────────────────────────────────
# I picked these to be colorblind-friendly and look good in print.

BLUE = "#4A90E2"
GREEN = "#66C2A5"
CORAL = "#F87171"
GOLD = "#F7D358"
PURPLE = "#9B7ED8"
TEAL = "#2EC4B6"
ORANGE = "#FF8C42"
SLATE = "#6B7B8D"

PALETTE = [BLUE, CORAL, GREEN, GOLD, PURPLE, TEAL, ORANGE, SLATE]

# Two-group comparisons (e.g., weekday vs weekend)
TWO_COLORS = [BLUE, CORAL]

# Three-group comparisons (e.g., sleep groups)
THREE_COLORS = [BLUE, GREEN, CORAL]

# For heatmaps
HEATMAP_CMAP = "RdBu_r"

# ── Significance markers ──────────────────────────────────────────────

def sig_label(p):
    """Return a significance marker for a p-value."""
    if p < 0.001:
        return "***"
    elif p < 0.01:
        return "**"
    elif p < 0.05:
        return "*"
    else:
        return "ns"


def effect_size_label(d):
    """Interpret Cohen's d magnitude."""
    d = abs(d)
    if d < 0.2:
        return "negligible"
    elif d < 0.5:
        return "small"
    elif d < 0.8:
        return "medium"
    else:
        return "large"


# ── Apply the style ───────────────────────────────────────────────────

def apply():
    """Set up the matplotlib/seaborn style for all figures in a notebook."""
    sns.set_theme(style="whitegrid", context="notebook", palette=PALETTE)

    mpl.rcParams.update({
        # Figure
        "figure.figsize": (8, 5),
        "figure.dpi": 150,
        "figure.facecolor": "white",
        "savefig.dpi": 300,
        "savefig.bbox": "tight",

        # Fonts
        "font.size": 11,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,

        # Grid — subtle
        "axes.grid": True,
        "grid.alpha": 0.3,
        "grid.linewidth": 0.6,

        # Axes
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.facecolor": "white",

        # Legend
        "legend.framealpha": 0.9,
        "legend.edgecolor": "0.8",
    })


# ── Helper: annotate a bar chart with a p-value bracket ───────────────

def annotate_significance(ax, x1, x2, y, p, offset=0.02):
    """
    Draw a bracket between two bars and label it with the significance.

    Parameters
    ----------
    ax : matplotlib Axes
    x1, x2 : x positions of the two bars
    y : height at which to draw the bracket (data coords)
    p : p-value
    offset : fraction of y-range to add above the bracket
    """
    label = sig_label(p)
    y_range = ax.get_ylim()[1] - ax.get_ylim()[0]
    h = y_range * offset

    ax.plot([x1, x1, x2, x2], [y, y + h, y + h, y],
            lw=1.2, color="0.3")
    ax.text((x1 + x2) / 2, y + h, f" {label} (p={p:.3f})",
            ha="center", va="bottom", fontsize=10, color="0.3")
