#!/usr/bin/env python3
"""
scripts/generate_manuscript_figures.py
--------------------------------------
Generates 7 publication-grade 300 DPI PNG figures for the Computers & Education
manuscript, replacing all ASCII diagrams with clean vector-rendered diagrams.
Outputs to: word_exports/Computers_and_Education_Submission/figures/
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(
    ROOT_DIR, "word_exports", "Computers_and_Education_Submission", "figures"
)

# Elsevier / Academic Color Palette
NAVY = "#1B365D"
BLUE = "#2C5F8A"
LIGHT_BLUE = "#EBF3FA"
TEAL = "#1F6E6C"
LIGHT_TEAL = "#E8F5F4"
AMBER = "#9A5B13"
LIGHT_AMBER = "#FDF4E7"
SLATE = "#4A5568"
LIGHT_GRAY = "#F7F9FC"
BORDER_GRAY = "#CBD5E1"
RED_ACCENT = "#9B2C2C"
LIGHT_RED = "#FFF5F5"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]


def draw_box(ax, x, y, w, h, title="", body="", facecolor=LIGHT_BLUE, edgecolor=BLUE,
             title_color=NAVY, body_color="#1E293B", title_size=9.2, body_size=8.0,
             lw=1.5, radius=0.014, align="center"):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.005,rounding_size={radius}",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    cx = x + w / 2.0 if align == "center" else x + 0.018
    ha = "center" if align == "center" else "left"

    if title and body:
        n_title_lines = title.count("\n") + 1
        n_body_lines = body.count("\n") + 1
        title_frac = min(0.38, 0.14 + 0.08 * n_title_lines)
        title_y = y + h * (1.0 - title_frac * 0.5)
        body_y = y + h * (1.0 - title_frac) * 0.50
        if n_body_lines >= 4:
            title_y = y + h - 0.025
            body_y = y + (h - 0.045) * 0.48
        ax.text(cx, title_y, title, ha=ha, va="center", fontsize=title_size,
                fontweight="bold", color=title_color, linespacing=1.2, zorder=3)
        ax.text(cx, body_y, body, ha=ha, va="center", fontsize=body_size,
                color=body_color, linespacing=1.3, zorder=3)
    elif title:
        ax.text(cx, y + h / 2.0, title, ha=ha, va="center", fontsize=title_size,
                fontweight="bold", color=title_color, linespacing=1.25, zorder=3)
    elif body:
        ax.text(cx, y + h / 2.0, body, ha=ha, va="center", fontsize=body_size,
                color=body_color, linespacing=1.3, zorder=3)


def draw_arrow(ax, x1, y1, x2, y2, label="", color=SLATE, rad=0.0, lw=1.6,
               label_offset=(0, 0), fontsize=7.8):
    arrow = FancyArrowPatch(
        (x1, y1), (x2, y2),
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=5.5,head_width=3.5",
        color=color, linewidth=lw, zorder=4
    )
    ax.add_patch(arrow)
    if label:
        mx = (x1 + x2) / 2.0 + label_offset[0]
        my = (y1 + y2) / 2.0 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=fontsize,
                fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.92),
                zorder=5)


def init_canvas(figsize, title_text):
    fig, ax = plt.subplots(figsize=figsize, dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    if title_text:
        ax.text(0.5, 0.975, title_text, ha="center", va="top",
                fontsize=11.5, fontweight="bold", color=NAVY)
    return fig, ax


def fig1_prefrontal_cerebellar():
    fig, ax = init_canvas((10.0, 5.6), "Prefrontal–Cerebellar Neurodevelopmental Coupling (Diamond, 2000, 2012)")

    draw_box(
        ax, 0.03, 0.54, 0.34, 0.32,
        title="Dorsolateral Prefrontal Cortex\n(DLPFC)",
        body="• Working Memory Buffer\n• Inhibitory Control (Go / No-Go)\n• Cognitive Flexibility & Rule Shifting\n• Algorithmic Sequencing & Planning",
        facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.2, body_size=8.2
    )
    draw_box(
        ax, 0.63, 0.54, 0.34, 0.32,
        title="Neocerebellum\n(Motor & Error-Prediction Hub)",
        body="• Rapid Motor Timing & Coordination\n• Forward Error-Prediction Models\n• Balance & Proprioceptive Feedback\n• Kinematic Chunking (Subroutines)",
        facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.2, body_size=8.2
    )

    draw_arrow(ax, 0.38, 0.75, 0.62, 0.75, label="Cortico-Ponto-Cerebellar\nTract",
               color=NAVY, label_offset=(0, 0.055), fontsize=7.6)
    draw_arrow(ax, 0.62, 0.62, 0.38, 0.62, label="Cerebello-Thalamo-Cortical\nFeedback",
               color=TEAL, label_offset=(0, -0.055), fontsize=7.6)

    draw_arrow(ax, 0.20, 0.53, 0.33, 0.36, color=BLUE, lw=1.7)
    draw_arrow(ax, 0.80, 0.53, 0.67, 0.36, color=TEAL, lw=1.7)

    draw_box(
        ax, 0.10, 0.06, 0.80, 0.28,
        title="Embodied Physical Education Input (Non-Automated, Cognitively Enriched)",
        body="Dynamic Agility Circuits  •  Life-Size Floor Grid Navigation  •  IF-THEN Inhibitory Tag\n"
             "→ Co-activates DLPFC + Neocerebellum → Accelerates Executive Functions & Early AI/CT Readiness",
        facecolor=LIGHT_AMBER, edgecolor=AMBER, title_color=AMBER, title_size=9.5, body_size=8.4
    )

    out = os.path.join(FIG_DIR, "Fig_1_Prefrontal_Cerebellar_Loop.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig2_rayyan_screening():
    fig, ax = init_canvas((9.2, 6.2), "Dual-Reviewer Blinded Rayyan Screening & Arbitration Pipeline")

    draw_box(ax, 0.28, 0.80, 0.44, 0.10, title="Raw Identified Records (N = 511)",
             body="PubMed (11) • Europe PMC (200) • Preprints (116) • OpenAlex/arXiv (184)",
             facecolor=LIGHT_GRAY, edgecolor=SLATE, title_size=9.5, body_size=8.0)
    draw_arrow(ax, 0.50, 0.79, 0.50, 0.71, label="Exact Deduplication (n = 19)", color=SLATE, label_offset=(0.16, 0))

    draw_box(ax, 0.28, 0.60, 0.44, 0.10, title="Unique Candidate Pool Screened (N = 492)",
             body="Blinded Title/Abstract Screening (100% Double-Screened)",
             facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.5, body_size=8.2)

    draw_arrow(ax, 0.38, 0.59, 0.23, 0.49, color=BLUE)
    draw_arrow(ax, 0.62, 0.59, 0.77, 0.49, color=TEAL)

    draw_box(ax, 0.05, 0.37, 0.36, 0.11, title="Reviewer 1 (ECE & CT Specialist)",
             body="Included: 84 (17.1%) | Excluded: 408 (82.9%)",
             facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.2, body_size=8.3)
    draw_box(ax, 0.59, 0.37, 0.36, 0.11, title="Reviewer 2 (Kinesiology & PE)",
             body="Included: 74 (15.0%) | Excluded: 418 (85.0%)",
             facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.2, body_size=8.3)

    draw_arrow(ax, 0.23, 0.36, 0.38, 0.26, color=BLUE)
    draw_arrow(ax, 0.77, 0.36, 0.62, 0.26, color=TEAL)

    draw_box(ax, 0.16, 0.15, 0.68, 0.10,
             title="Inter-Rater Reliability & Discordant Arbitration",
             body="κ = 0.8341 (95% CI [0.7664, 0.9019]), P_o = 95.53%  |  22 Conflicts (17 bilateral, 5 PI) → +14 Incl / -8 Excl",
             facecolor=LIGHT_AMBER, edgecolor=AMBER, title_color=AMBER, title_size=9.3, body_size=8.2)

    draw_arrow(ax, 0.50, 0.14, 0.50, 0.08, color=NAVY)
    draw_box(ax, 0.26, 0.01, 0.48, 0.065,
             title="Final Full-Text Advancement: n = 82 Candidates (16.7%)",
             facecolor=NAVY, edgecolor=NAVY, title_color="white", title_size=9.5)

    out = os.path.join(FIG_DIR, "Fig_2_Rayyan_Screening_Pipeline.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig3_prisma_flow():
    fig, ax = init_canvas((10.4, 8.0), "PRISMA 2020 Systematic Review Flow Diagram")

    stages = [
        (0.84, "IDENTIFICATION", NAVY),
        (0.62, "SCREENING", BLUE),
        (0.41, "ELIGIBILITY", TEAL),
        (0.11, "INCLUDED", AMBER),
    ]
    for sy, slabel, scol in stages:
        ax.text(0.03, sy, slabel, ha="center", va="center", rotation=90,
                fontsize=8.2, fontweight="bold", color="white",
                bbox=dict(boxstyle="round,pad=0.32", facecolor=scol, edgecolor=scol))

    draw_box(ax, 0.09, 0.76, 0.44, 0.15,
             title="Records Identified (N = 9,019 Total Hits)",
             body="PubMed (11) • Europe PMC (5,500) • Preprints (116)\nOpenAlex (3,222) • arXiv via OpenAlex (170)\nRaw Ingested Pool: n = 511",
             facecolor=LIGHT_BLUE, edgecolor=NAVY, title_size=9.0, body_size=7.8)

    draw_box(ax, 0.58, 0.78, 0.39, 0.11,
             title="Exact Duplicates Removed",
             body="n = 19 (DOI / Title-normalized match)",
             facecolor=LIGHT_GRAY, edgecolor=BORDER_GRAY, title_color=SLATE, title_size=8.8, body_size=7.9)
    draw_arrow(ax, 0.54, 0.835, 0.57, 0.835, color=SLATE)

    draw_arrow(ax, 0.31, 0.75, 0.31, 0.69, color=NAVY)
    draw_box(ax, 0.09, 0.56, 0.44, 0.12,
             title="Unique Records Screened (n = 492)",
             body="Dual-reviewer blinded Title/Abstract screening\nκ = 0.8341 (95% CI [0.7664, 0.9019])",
             facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.0, body_size=7.9)

    draw_box(ax, 0.58, 0.56, 0.39, 0.12,
             title="Excluded at Title / Abstract (n = 410)",
             body="EC1 Age ≥7/adult (126) • EC2 Screen-only (142)\nEC3 No CT/EF (74) • EC4 Non-empirical (68)",
             facecolor=LIGHT_RED, edgecolor=RED_ACCENT, title_color=RED_ACCENT, title_size=8.8, body_size=7.6)
    draw_arrow(ax, 0.54, 0.62, 0.57, 0.62, color=RED_ACCENT)

    draw_arrow(ax, 0.31, 0.55, 0.31, 0.48, color=BLUE)
    draw_box(ax, 0.09, 0.35, 0.44, 0.12,
             title="Full-Text Reports Sought (n = 82)",
             body="Reports Retrieved & Assessed: n = 78",
             facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.0, body_size=8.0)

    draw_box(ax, 0.58, 0.36, 0.39, 0.10,
             title="Not Retrieved (n = 4)",
             body="Paywalled abstracts / unavailable full text",
             facecolor=LIGHT_GRAY, edgecolor=BORDER_GRAY, title_color=SLATE, title_size=8.8, body_size=7.8)
    draw_arrow(ax, 0.54, 0.41, 0.57, 0.41, color=SLATE)

    draw_arrow(ax, 0.31, 0.34, 0.31, 0.21, color=TEAL)
    draw_box(ax, 0.58, 0.21, 0.39, 0.12,
             title="Excluded at Full-Text (n = 43)",
             body="EC1 Age >6.99 (11) • EC2 Seated/tabletop (14)\nEC3 No cognitive/CT outcome (10) • EC4 Reviews (8)",
             facecolor=LIGHT_RED, edgecolor=RED_ACCENT, title_color=RED_ACCENT, title_size=8.8, body_size=7.6)
    draw_arrow(ax, 0.31, 0.27, 0.57, 0.27, color=RED_ACCENT)

    draw_box(ax, 0.09, 0.03, 0.88, 0.16,
             title="Studies Included in Qualitative & Quantitative Synthesis (n = 35; N = 2,071)",
             body="• Cohort 1 — Direct Intersection (PE + CT/AI): n = 18 studies (N = 995 preschool children)\n"
                  "• Cohort 2 — Foundational Precursors (Gross-Motor PE → EF): n = 17 studies (N = 1,076 preschool children)",
             facecolor=LIGHT_AMBER, edgecolor=AMBER, title_color=AMBER, title_size=9.2, body_size=8.2)

    out = os.path.join(FIG_DIR, "Fig_3_PRISMA_2020_Flow_Diagram.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig4_intervention_taxonomy():
    fig, ax = init_canvas((9.6, 4.8), "Taxonomy of Included Interventions Across the 35-Study Corpus (N = 2,071)")

    draw_box(
        ax, 0.04, 0.14, 0.44, 0.72,
        title="COHORT 1: Direct Intersection (n = 18, N = 995)",
        body="Whole-body movement coupled with CT/AI rules\n\n"
             "1. Unplugged Kinesthetic Floor Coding (n = 6)\n"
             "   Life-size floor grids, obstacle debugging,\n"
             "   physical arrow cards (d = 0.68–0.85)\n\n"
             "2. Gross-Motor Floor Robotics (n = 8)\n"
             "   Screen-free programmable robots requiring\n"
             "   crawling, chasing & spatial tracking\n\n"
             "3. Interactive Floors & Active Sensors (n = 4)\n"
             "   Projected grids & motion-tracking play",
        facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.8, body_size=8.3, align="left"
    )
    draw_box(
        ax, 0.52, 0.14, 0.44, 0.72,
        title="COHORT 2: Foundational Precursors (n = 17, N = 1,076)",
        body="Gross-motor PE targeting EF & spatial precursors\n\n"
             "1. Cognitively Engaging PE Circuits (n = 8)\n"
             "   Dual-task agility, rule-switching games,\n"
             "   inhibitory motor braking (g up to 1.49)\n\n"
             "2. Dynamic Balance & Mini-Trampolines (n = 4)\n"
             "   Proprioceptive cerebellar stimulation\n"
             "   enhancing spatial working memory\n\n"
             "3. Structured FMS & Outdoor Play (n = 5)\n"
             "   Locomotor & object-control skill mastery",
        facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.8, body_size=8.3, align="left"
    )

    out = os.path.join(FIG_DIR, "Fig_4_Intervention_Taxonomy.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig5_embodied_mechanisms():
    fig, ax = init_canvas((9.6, 5.4), "The Embodied Neurocognitive Scaffolding Architecture")

    draw_box(
        ax, 0.04, 0.58, 0.29, 0.28,
        title="Mechanism 1:\nSensorimotor Grounding",
        body="• Papert's Body Syntonicity\n• Glenberg's Indexical Hypothesis\n• 1 Hop = 1 Command\n• Proprioceptive Debugging",
        facecolor=LIGHT_BLUE, edgecolor=BLUE, title_size=9.3, body_size=8.1
    )
    draw_box(
        ax, 0.355, 0.58, 0.29, 0.28,
        title="Mechanism 2:\nCognitive Offloading",
        body="• Wilson's Facet 3 Offloading\n• Bypasses 2±1 WM Limit\n• Floor Grids as Registers\n• Zero Extraneous GUI Load",
        facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.3, body_size=8.1
    )
    draw_box(
        ax, 0.67, 0.58, 0.29, 0.28,
        title="Mechanism 3:\nPrefrontal–Cerebellar Coupling",
        body="• Diamond's Coupling Model\n• DLPFC + Neocerebellum\n• Inhibitory Braking (Go/No-Go)\n• Kinematic Chunking",
        facecolor=LIGHT_AMBER, edgecolor=AMBER, title_color=AMBER, title_size=9.3, body_size=8.1
    )

    draw_arrow(ax, 0.185, 0.57, 0.34, 0.39, color=BLUE)
    draw_arrow(ax, 0.50, 0.57, 0.50, 0.39, color=TEAL)
    draw_arrow(ax, 0.815, 0.57, 0.66, 0.39, color=AMBER)

    draw_box(
        ax, 0.10, 0.08, 0.80, 0.29,
        title="Convergent Developmental Outcomes (Early Childhood AI & CT Readiness)",
        body="• Algorithmic Sequencing & Planning (d = 0.64–0.85)    • Spatial Orientation & Debugging (d = 0.50–0.74)\n"
             "• Working Memory & Inhibitory Control (d = 0.54–1.49)  • WHO-Compliant MVPA & Fundamental Motor Skills",
        facecolor=NAVY, edgecolor=NAVY, title_color="white", body_color="#E2E8F0",
        title_size=10.0, body_size=8.8
    )

    out = os.path.join(FIG_DIR, "Fig_5_Embodied_Mechanisms.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig6_research_dichotomy():
    fig, ax = init_canvas((9.8, 6.2), "The Current Research Dichotomy and Embodied Synthesis Bridge")

    draw_box(
        ax, 0.03, 0.56, 0.445, 0.32,
        title="PARADIGM A: Sedentary AI / Tech Education",
        body="• Tablet & screen-based apps (ScratchJr, etc.)\n• Sedentary, confined to tables and chairs\n"
             "• Disembodied 2D symbol manipulation\n• High extraneous load on preschool WM\n• Violates WHO screen-time limits (<60 min/d)",
        facecolor=LIGHT_RED, edgecolor=RED_ACCENT, title_color=RED_ACCENT, title_size=8.8, body_size=7.9, align="left"
    )
    draw_box(
        ax, 0.525, 0.56, 0.445, 0.32,
        title="PARADIGM B: Traditional Physical Education",
        body="• Gross-motor fitness, running, basic games\n• Isolated from technological/AI literacy\n"
             "• Purely physiological & motor focus\n• Misses opportunity for algorithmic scaffolding\n• Treated as recess rather than cognitive inquiry",
        facecolor=LIGHT_GRAY, edgecolor=SLATE, title_color=SLATE, title_size=8.8, body_size=7.9, align="left"
    )

    draw_arrow(ax, 0.25, 0.55, 0.40, 0.45, color=RED_ACCENT)
    draw_arrow(ax, 0.75, 0.55, 0.60, 0.45, color=SLATE)

    draw_box(
        ax, 0.10, 0.28, 0.80, 0.16,
        title="THE CRITICAL RESEARCH GAP",
        body="Historical kinesiology–CS silo: lack of empirical trials integrating gross-motor PE\n"
             "with foundational AI and computational thinking pedagogy in early childhood.",
        facecolor=LIGHT_AMBER, edgecolor=AMBER, title_color=AMBER, title_size=9.2, body_size=8.2
    )

    draw_arrow(ax, 0.50, 0.27, 0.50, 0.21, color=TEAL, lw=2.0)

    draw_box(
        ax, 0.08, 0.03, 0.84, 0.17,
        title="THE SYNTHESIS BRIDGE: Embodied Physical Education for AI Readiness",
        body="100% Screen-Free Whole-Body Kinesthetic Grounding + Unplugged CT Rules + Embodied Play\n"
             "→ Developmentally congruent, WHO-healthy, cognitively robust early AI readiness",
        facecolor=LIGHT_TEAL, edgecolor=TEAL, title_color=TEAL, title_size=9.3, body_size=8.2
    )

    out = os.path.join(FIG_DIR, "Fig_6_Research_Dichotomy_Bridge.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def fig7_future_agenda():
    fig, ax = init_canvas((9.6, 5.6), "Five-Pillar Future Empirical Research Agenda")

    pillars = [
        ("Pillar 1: 5-Arm Factorial Cluster-RCT",
         "Dismantle active ingredients: Arm 1 (Embodied PE+CT), Arm 2 (Seated Tangible Robotics),\n"
         "Arm 3 (Sedentary Tablet Coding), Arm 4 (Intensity-Matched PE-Only), Arm 5 (BAU Control).",
         LIGHT_BLUE, BLUE, NAVY),
        ("Pillar 2: Mobile Neuroimaging (Wearable fNIRS)",
         "16-channel wireless fNIRS over bilateral DLPFC (BA 9/46) and SMA/M1 during active\n"
         "floor grid navigation vs. seated tablet coding (spline + wavelet motion correction).",
         LIGHT_TEAL, TEAL, TEAL),
        ("Pillar 3: Longitudinal Cohort Tracking (Age 4 to Grade 3)",
         "Track cohorts from preschool (T0-T2) through Grade 1 (Age 6.5) and Grade 3 (Age 8.5)\n"
         "measuring TEMA-3 math transfer, formal coding, EF resilience, and habitual MVPA.",
         LIGHT_AMBER, AMBER, AMBER),
        ("Pillar 4: Standardized PE-AI-CT Assessment Battery",
         "Validated 100% screen-free, pencil-free floor-based tasks separating motor maturity\n"
         "from algorithmic sequencing, debugging, perception-action loops, and bias detection.",
         LIGHT_BLUE, BLUE, NAVY),
        ("Pillar 5: Inclusive Neurodivergent Pedagogy (UDL)",
         "Evaluate embodied computing for children with ADHD, ASD, and DCD plus early\n"
         "3.0-3.7 yr cohorts previously absent from 100% of the 35-study literature.",
         LIGHT_TEAL, TEAL, TEAL),
    ]

    y_top = 0.76
    step = 0.17
    for idx, (ptitle, pbody, fc, ec, tc) in enumerate(pillars):
        y = y_top - idx * step
        draw_box(ax, 0.05, y, 0.90, 0.14, title=ptitle, body=pbody,
                 facecolor=fc, edgecolor=ec, title_color=tc,
                 title_size=9.4, body_size=8.1, align="left")

    out = os.path.join(FIG_DIR, "Fig_7_Future_Research_Agenda.png")
    fig.savefig(out, dpi=300, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)


def main():
    os.makedirs(FIG_DIR, exist_ok=True)
    fig1_prefrontal_cerebellar()
    fig2_rayyan_screening()
    fig3_prisma_flow()
    fig4_intervention_taxonomy()
    fig5_embodied_mechanisms()
    fig6_research_dichotomy()
    fig7_future_agenda()
    files = sorted(os.listdir(FIG_DIR))
    print(f"Generated {len(files)} 300-DPI figures in {FIG_DIR}:")
    for fn in files:
        sz = os.path.getsize(os.path.join(FIG_DIR, fn)) / 1024.0
        print(f"  - {fn} ({sz:.1f} KB)")


if __name__ == "__main__":
    main()
