#!/usr/bin/env python3
"""
scripts/export_computers_and_education.py
-----------------------------------------
Generates an Elsevier "Computers & Education" submission-ready Word package
inside `word_exports/Computers_and_Education_Submission/`:
  1. 01_Title_Page.docx          (Author details, affiliations, CRediT, COI, Funding, Data)
  2. 02_Highlights.docx          (5 bullets, each strictly <= 85 characters incl. spaces)
  3. 03_Manuscript_Anonymized.docx (Double-anonymized, Times New Roman 12pt, double-spaced,
                                    1-inch margins, <=250-word Abstract, <=7 Keywords,
                                    Elsevier horizontal-rule tables, APA 7th hanging-indent refs)
"""

import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_MD = os.path.join(ROOT_DIR, "SYNTHESIS_AND_RESEARCH_GAP_REPORT.md")
OUT_DIR = os.path.join(ROOT_DIR, "word_exports", "Computers_and_Education_Submission")
FIG_DIR = os.path.join(OUT_DIR, "figures")

FIGURE_SPECS = [
    (
        "Fig_1_Prefrontal_Cerebellar_Loop.png",
        "Prefrontal–cerebellar neurodevelopmental coupling model (adapted from Diamond, 2000, 2012) illustrating bidirectional pathways co-activated by cognitively enriched physical education.",
    ),
    (
        "Fig_2_Rayyan_Screening_Pipeline.png",
        "Dual-reviewer blinded Rayyan screening and arbitration pipeline across 492 unique candidate records (Cohen's κ = 0.8341, 95% CI [0.7664, 0.9019]).",
    ),
    (
        "Fig_3_PRISMA_2020_Flow_Diagram.png",
        "PRISMA 2020 systematic review flow diagram detailing database identification (9,019 hits), title/abstract screening (n = 492), full-text assessment (n = 78), and final inclusion (n = 35; N = 2,071).",
    ),
    (
        "Fig_4_Intervention_Taxonomy.png",
        "Taxonomy of included interventions across Cohort 1 (Direct Intersection: n = 18, N = 995) and Cohort 2 (Foundational Precursors: n = 17, N = 1,076).",
    ),
    (
        "Fig_5_Embodied_Mechanisms.png",
        "Embodied neurocognitive scaffolding architecture linking sensorimotor grounding, external working memory offloading, and prefrontal–cerebellar coupling to early AI and computational thinking outcomes.",
    ),
    (
        "Fig_6_Research_Dichotomy_Bridge.png",
        "The current research dichotomy between sedentary digital coding and traditional physical education, and the embodied physical education synthesis bridge.",
    ),
    (
        "Fig_7_Future_Research_Agenda.png",
        "Five-pillar future empirical research agenda integrating multi-arm factorial cluster-RCTs, mobile fNIRS neuroimaging, longitudinal tracking, standardized PE-AI-CT assessment, and neurodivergent inclusion.",
    ),
]

MANUSCRIPT_TITLE = (
    "Bridging the Sensorimotor Foundation to Algorithmic Thought: A PRISMA Systematic "
    "Literature Review and Empirical Gap Analysis of Physical Education in Early "
    "Childhood AI Readiness"
)

HIGHLIGHTS = [
    "35 studies (N = 2,071 preschoolers) show embodied PE boosts early AI/CT readiness.",
    "Embodied movement outperforms tablet coding in sequencing (d = 0.64 to 0.85).",
    "Gross-motor CT scaffolds working memory (d = 0.54-0.72) and inhibition (d <= 1.49).",
    "Three mechanisms: body syntonicity, floor offloading, prefrontal-cerebellar coupling.",
    "Proposes 5-arm cluster-RCT and mobile fNIRS agenda to bridge the PE-CS research gap.",
]

CONDENSED_ABSTRACT = (
    "Background: Curricular mandates increasingly introduce computational thinking (CT) and "
    "artificial intelligence (AI) literacy in early childhood education, yet instruction relies "
    "heavily on sedentary tablet apps that conflict with pre-operational cognition and WHO "
    "screen-time limits (<60 min/day). "
    "Objectives: This PRISMA 2020 systematic review evaluates physical education (PE)—structured "
    "gross-motor locomotion, balance, spatial floor navigation, and embodied play—as a "
    "pedagogical foundation for preschool CT, executive functions (EF), and AI readiness. "
    "Methods: Searches across PubMed, Europe PMC, OpenAlex, and preprint servers (arXiv, "
    "bioRxiv/medRxiv) yielded 492 unique records screened by two independent reviewers "
    "(kappa = 0.8341, 95% CI [0.7664, 0.9019], 95.53% agreement). "
    "Results: Thirty-five empirical studies (N = 2,071 preschoolers aged 3.8-6.0 years across "
    "17 countries/regions) met inclusion criteria: 18 Direct Intersection studies (N = 995) "
    "coupling whole-body movement with computational rules or screen-free robotics, and 17 "
    "Foundational Precursor studies (N = 1,076) targeting EF through gross-motor PE. Embodied "
    "interventions outperformed sedentary tablet instruction in algorithmic sequencing "
    "(d = 0.64-0.85), spatial problem solving (d = 0.50-0.74), working memory (d = 0.54-0.72), "
    "and inhibitory control (d = 0.59-1.49). "
    "Conclusions: Efficacy is driven by sensorimotor grounding (body syntonicity), external "
    "working memory offloading onto floor grids, and prefrontal-cerebellar co-activation. "
    "We identify acute gaps—kinesiology-CS silos, scarce longitudinal RCTs, zero neurodivergent "
    "cohorts, and no mobile neuroimaging—and outline a 5-arm cluster-RCT and wearable fNIRS "
    "research agenda."
)

KEYWORDS = [
    "Early childhood education",
    "Artificial intelligence literacy",
    "Computational thinking",
    "Physical education",
    "Embodied cognition",
    "Executive functions",
    "PRISMA systematic review",
]

INLINE_TOKEN_RE = re.compile(
    r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))"
)


def _replace_frac(expr):
    # Replace simple and nested \frac{num}{den} iteratively
    pattern = re.compile(r"\\frac\{([^{}]+)\}\{([^{}]+)\}")
    while pattern.search(expr):
        expr = pattern.sub(r"(\1) / (\2)", expr)
    return expr


def _replace_sqrt(expr):
    pattern = re.compile(r"\\sqrt\{([^{}]+)\}")
    while pattern.search(expr):
        expr = pattern.sub(r"√[\1]", expr)
    return expr


def clean_latex_expr(expr):
    expr = _replace_frac(expr)
    expr = _replace_sqrt(expr)
    expr = re.sub(r"\\text\{([^{}]*)\}", r"\1", expr)
    replacements = [
        (r"\kappa", "κ"),
        (r"\Delta", "Δ"),
        (r"\eta^2", "η²"),
        (r"\eta", "η"),
        (r"\pm", "±"),
        (r"\times", "×"),
        (r"\ge", "≥"),
        (r"\le", "≤"),
        (r"\rightarrow", "→"),
        (r"\%", "%"),
        (r"\quad", "  "),
        (r"^2", "²"),
        (r"_2", "₂"),
        (r"_o", "ₒ"),
        (r"_e", "ₑ"),
        (r"_+", "+"),
        (r"_-", "−"),
    ]
    for old, new in replacements:
        expr = expr.replace(old, new)
    expr = expr.replace("{", "").replace("}", "")
    return expr.strip()


def strip_all_latex(text):
    # Replace display math $$...$$ first, then inline $...$
    text = re.sub(r"\$\$([^$]+)\$\$", lambda m: clean_latex_expr(m.group(1)), text)
    text = re.sub(r"\$([^$\n]+)\$", lambda m: clean_latex_expr(m.group(1)), text)
    return text


def configure_elsevier_doc(anonymize=True):
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 2.0
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.space_before = Pt(0)

    if anonymize:
        doc.core_properties.author = ""
        doc.core_properties.last_modified_by = ""
        doc.core_properties.comments = ""
        doc.core_properties.company = ""

    return doc


def add_page_number_footer(doc):
    footer = doc.sections[0].footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fldSimple = OxmlElement("w:fldSimple")
    fldSimple.set(qn("w:instr"), "PAGE")
    p._p.append(fldSimple)


def add_running_header(doc, text):
    header = doc.sections[0].header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(100, 100, 100)


def set_elsevier_table_borders(table):
    """APA / Elsevier style: horizontal rules only (top, header-bottom, bottom)."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:left w:val="none"/>'
        '<w:right w:val="none"/>'
        '<w:insideH w:val="none"/>'
        '<w:insideV w:val="none"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)


def set_row_bottom_border(row, sz="6", color="000000"):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            "</w:tcBorders>"
        )
        tcPr.append(tcBorders)


def add_formatted_runs(paragraph, text, font_name="Times New Roman", size=12, color=None, force_bold=False):
    # Clean HTML line breaks and convert inline LaTeX ($...$) to clean Unicode
    text = text.replace("<br>", "\n").replace("<br/>", "\n")
    text = strip_all_latex(text)
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos : m.start()])
            r.font.name = font_name
            r.font.size = Pt(size)
            if force_bold:
                r.bold = True
            if color:
                r.font.color.rgb = color
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            r.bold = True
            r.font.name = font_name
            r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        elif tok.startswith("*") and tok.endswith("*"):
            r = paragraph.add_run(tok[1:-1])
            r.italic = True
            if force_bold:
                r.bold = True
            r.font.name = font_name
            r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        elif tok.startswith("`") and tok.endswith("`"):
            r = paragraph.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(8.5, size - 1.5))
            if force_bold:
                r.bold = True
            if color:
                r.font.color.rgb = color
        elif tok.startswith("[") and "](" in tok:
            label = tok[1 : tok.index("](")]
            r = paragraph.add_run(label)
            r.font.name = font_name
            r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        pos = m.end()

    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.font.name = font_name
        r.font.size = Pt(size)
        if force_bold:
            r.bold = True
        if color:
            r.font.color.rgb = color


def is_table_separator(line):
    stripped = line.strip()
    if not stripped.startswith("|"):
        return False
    cells = [c.strip() for c in stripped.strip("|").split("|")]
    return all(re.match(r"^:?-{2,}:?$", c) for c in cells if c != "")


def parse_table_row(line):
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [c.strip() for c in stripped.split("|")]


def build_title_page():
    doc = configure_elsevier_doc(anonymize=False)

    p_type = doc.add_paragraph()
    p_type.paragraph_format.space_after = Pt(12)
    r = p_type.add_run("Article Type: Review Article (PRISMA 2020 Systematic Review)")
    r.italic = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(18)
    rt = p_title.add_run(MANUSCRIPT_TITLE)
    rt.bold = True
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(15)

    sections = [
        ("Authors", "[Author 1 Name]ᵃ*, [Author 2 Name]ᵇ, [Author 3 Name]ᵃ"),
        (
            "Affiliations",
            "ᵃ [Department / Faculty, University Name, City, Country]\n"
            "ᵇ [Department of Kinesiology / Physical Education, University Name, City, Country]",
        ),
        (
            "Corresponding Author",
            "* Corresponding author: [Full Name, Academic Title], [Full Postal Address]. "
            "E-mail address: [corresponding.author@university.edu]. ORCID: [0000-0000-0000-0000].",
        ),
        (
            "CRediT Authorship Contribution Statement",
            "[Author 1]: Conceptualization, Methodology, Formal analysis, Investigation, Writing – original draft, Project administration.\n"
            "[Author 2]: Conceptualization, Methodology (Kinesiology & Motor Learning), Validation, Writing – review & editing.\n"
            "[Author 3]: Supervision, Arbitration, Methodology, Writing – review & editing.",
        ),
        (
            "Declaration of Competing Interest",
            "The authors declare that they have no known competing financial interests or personal "
            "relationships that could have appeared to influence the work reported in this paper. "
            "No commercial educational technology or hardware company funded or influenced this review.",
        ),
        (
            "Funding",
            "This research did not receive any specific grant from funding agencies in the public, "
            "commercial, or not-for-profit sectors. [Update with grant number if applicable.]",
        ),
        (
            "Data Availability",
            "All search logs, Rayyan screening records, PRISMA flow counts, and the 35-study "
            "extraction matrix (CSV and Markdown) are openly archived in the project repository "
            "and will be deposited in OSF/Zenodo upon publication.",
        ),
        (
            "Ethics Statement",
            "This study is a systematic literature review of published empirical studies and did not "
            "involve primary data collection from human participants.",
        ),
    ]

    for label, body in sections:
        p_lbl = doc.add_paragraph()
        p_lbl.paragraph_format.space_before = Pt(10)
        p_lbl.paragraph_format.space_after = Pt(2)
        p_lbl.paragraph_format.line_spacing = 1.5
        rl = p_lbl.add_run(label)
        rl.bold = True
        rl.font.name = "Times New Roman"
        rl.font.size = Pt(12)

        p_body = doc.add_paragraph()
        p_body.paragraph_format.space_after = Pt(6)
        p_body.paragraph_format.line_spacing = 1.5
        rb = p_body.add_run(body)
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(12)

    out_path = os.path.join(OUT_DIR, "01_Title_Page.docx")
    doc.save(out_path)
    return out_path


def build_highlights():
    doc = configure_elsevier_doc(anonymize=True)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(12)
    rt = p_title.add_run("Highlights")
    rt.bold = True
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(14)

    for h in HIGHLIGHTS:
        assert len(h) <= 85, f"Highlight exceeds 85 chars ({len(h)}): {h}"
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(h)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    out_path = os.path.join(OUT_DIR, "02_Highlights.docx")
    doc.save(out_path)
    return out_path


def build_anonymized_manuscript():
    with open(SRC_MD, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    doc = configure_elsevier_doc(anonymize=True)
    add_page_number_footer(doc)
    add_running_header(doc, "Embodied Physical Education for Preschool AI Readiness")

    # Title (no authors - double-anonymized)
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(12)
    rt = p_title.add_run(MANUSCRIPT_TITLE)
    rt.bold = True
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(14)

    # Abstract (<= 250 words)
    abs_words = CONDENSED_ABSTRACT.split()
    assert len(abs_words) <= 250, f"Abstract exceeds 250 words: {len(abs_words)}"

    p_abs_h = doc.add_paragraph()
    p_abs_h.paragraph_format.space_before = Pt(6)
    p_abs_h.paragraph_format.space_after = Pt(4)
    rah = p_abs_h.add_run("Abstract")
    rah.bold = True
    rah.font.name = "Times New Roman"
    rah.font.size = Pt(12)

    p_abs = doc.add_paragraph()
    p_abs.paragraph_format.space_after = Pt(8)
    add_formatted_runs(p_abs, CONDENSED_ABSTRACT, size=12)

    # Keywords (1 to 7 keywords)
    assert 1 <= len(KEYWORDS) <= 7
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_after = Pt(12)
    r_kw_lbl = p_kw.add_run("Keywords: ")
    r_kw_lbl.bold = True
    r_kw_lbl.font.name = "Times New Roman"
    r_kw_lbl.font.size = Pt(12)
    r_kw_val = p_kw.add_run("; ".join(KEYWORDS))
    r_kw_val.italic = True
    r_kw_val.font.name = "Times New Roman"
    r_kw_val.font.size = Pt(12)

    doc.add_page_break()

    # Skip front matter in SRC_MD up to "## 1. Introduction"
    start_idx = 0
    for idx, ln in enumerate(lines):
        if ln.strip().startswith("## 1. Introduction"):
            start_idx = idx
            break

    i = start_idx
    n = len(lines)
    in_code = False
    code_lines = []
    in_references = False
    table_counter = 0
    figure_counter = 0

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_lines = []
            else:
                in_code = False
                if figure_counter < len(FIGURE_SPECS):
                    fig_file, fig_caption = FIGURE_SPECS[figure_counter]
                    figure_counter += 1
                    fig_path = os.path.join(FIG_DIR, fig_file)
                    if os.path.exists(fig_path):
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.space_before = Pt(8)
                        p_img.paragraph_format.space_after = Pt(4)
                        p_img.paragraph_format.line_spacing = 1.0
                        p_img.paragraph_format.keep_with_next = True
                        p_img.add_run().add_picture(fig_path, width=Inches(6.3))

                        p_cap = doc.add_paragraph()
                        p_cap.paragraph_format.space_before = Pt(2)
                        p_cap.paragraph_format.space_after = Pt(10)
                        p_cap.paragraph_format.line_spacing = 1.15
                        rc_lbl = p_cap.add_run(f"Fig. {figure_counter}. ")
                        rc_lbl.bold = True
                        rc_lbl.font.name = "Times New Roman"
                        rc_lbl.font.size = Pt(10.5)
                        rc_txt = p_cap.add_run(fig_caption)
                        rc_txt.font.name = "Times New Roman"
                        rc_txt.font.size = Pt(10.5)
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if stripped == "" or re.match(r"^-{3,}$", stripped):
            i += 1
            continue

        h_match = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if h_match:
            level = len(h_match.group(1)) - 1  # ## -> 1, ### -> 2, #### -> 3
            title_text = h_match.group(2).strip()
            if title_text.lower().startswith("references"):
                in_references = True
                # Insert anonymized Elsevier declarations just before References
                for decl_title, decl_body in [
                    (
                        "CRediT authorship contribution statement",
                        "[Anonymized for peer review; see Title Page.]",
                    ),
                    (
                        "Declaration of competing interest",
                        "The authors declare that they have no known competing financial interests "
                        "or personal relationships that could have appeared to influence the work "
                        "reported in this paper.",
                    ),
                    (
                        "Data availability",
                        "All search queries, screening logs, and the 35-study extraction matrix "
                        "are available in the supplementary files.",
                    ),
                ]:
                    pdh = doc.add_paragraph()
                    pdh.paragraph_format.space_before = Pt(10)
                    pdh.paragraph_format.space_after = Pt(2)
                    rdh = pdh.add_run(decl_title)
                    rdh.bold = True
                    rdh.font.name = "Times New Roman"
                    rdh.font.size = Pt(12)

                    pdb = doc.add_paragraph()
                    pdb.paragraph_format.space_after = Pt(6)
                    rdb = pdb.add_run(decl_body)
                    rdb.font.name = "Times New Roman"
                    rdb.font.size = Pt(12)

            p_h = doc.add_paragraph()
            p_h.paragraph_format.space_before = Pt(12 if level == 1 else 8)
            p_h.paragraph_format.space_after = Pt(4)
            p_h.paragraph_format.keep_with_next = True
            add_formatted_runs(
                p_h,
                title_text,
                size=12,
                force_bold=(level <= 2),
            )
            if level >= 3:
                for run in p_h.runs:
                    run.italic = True
            i += 1
            continue

        # Markdown table -> Elsevier horizontal-rule table
        if stripped.startswith("|") and i + 1 < n and is_table_separator(lines[i + 1]):
            headers = parse_table_row(line)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(parse_table_row(lines[i]))
                i += 1

            table_counter += 1
            p_cap = doc.add_paragraph()
            p_cap.paragraph_format.space_before = Pt(8)
            p_cap.paragraph_format.space_after = Pt(2)
            p_cap.paragraph_format.line_spacing = 1.15
            p_cap.paragraph_format.keep_with_next = True
            rc = p_cap.add_run(f"Table {table_counter}")
            rc.bold = True
            rc.font.name = "Times New Roman"
            rc.font.size = Pt(10.5)

            num_cols = max([len(headers)] + [len(r) for r in rows])
            tbl = doc.add_table(rows=1 + len(rows), cols=num_cols)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_elsevier_table_borders(tbl)

            hdr_cells = tbl.rows[0].cells
            set_row_bottom_border(tbl.rows[0], sz="6", color="000000")
            for c_idx in range(num_cols):
                txt = headers[c_idx] if c_idx < len(headers) else ""
                p = hdr_cells[c_idx].paragraphs[0]
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                add_formatted_runs(p, txt, size=9.5, force_bold=True)

            for r_idx, row_data in enumerate(rows):
                row_cells = tbl.rows[r_idx + 1].cells
                for c_idx in range(num_cols):
                    txt = row_data[c_idx] if c_idx < len(row_data) else ""
                    p = row_cells[c_idx].paragraphs[0]
                    p.paragraph_format.line_spacing = 1.0
                    p.paragraph_format.space_before = Pt(2.5)
                    p.paragraph_format.space_after = Pt(2.5)
                    add_formatted_runs(p, txt, size=9.0)

            p_sp = doc.add_paragraph()
            p_sp.paragraph_format.space_after = Pt(4)
            continue

        # Lists
        ul_match = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        if ul_match:
            item_text = ul_match.group(2).strip()
            if in_references:
                # APA 7th hanging indent for reference items
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Inches(0.5)
                p.paragraph_format.first_line_indent = Inches(-0.5)
                p.paragraph_format.line_spacing = 2.0
                p.paragraph_format.space_after = Pt(0)
                add_formatted_runs(p, item_text, size=12)
            else:
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.line_spacing = 2.0
                p.paragraph_format.space_after = Pt(0)
                add_formatted_runs(p, item_text, size=12)
            i += 1
            continue

        ol_match = re.match(r"^(\s*)\d+\.\s+(.*)$", line)
        if ol_match:
            item_text = ol_match.group(2).strip()
            p = doc.add_paragraph(style="List Number")
            p.paragraph_format.line_spacing = 2.0
            p.paragraph_format.space_after = Pt(0)
            add_formatted_runs(p, item_text, size=12)
            i += 1
            continue

        # Display math
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(clean_latex_expr(stripped[2:-2]))
            r.italic = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            i += 1
            continue

        # Regular body paragraph
        p = doc.add_paragraph()
        add_formatted_runs(p, stripped, size=12)
        i += 1

    candidates = [
        os.path.join(OUT_DIR, "03_Manuscript_Anonymized.docx"),
        os.path.join(OUT_DIR, "03_Manuscript_Anonymized_with_Figures.docx"),
        os.path.join(OUT_DIR, "03_Manuscript_Anonymized_Clean.docx"),
        os.path.join(OUT_DIR, "03_Manuscript_Anonymized_Final.docx"),
    ]
    out_path = candidates[-1]
    for cand in candidates:
        try:
            doc.save(cand)
            out_path = cand
            break
        except PermissionError:
            continue
    return out_path, len(abs_words)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    p1 = build_title_page()
    p2 = build_highlights()
    p3, abs_wc = build_anonymized_manuscript()
    print(f"Created: {os.path.relpath(p1, ROOT_DIR)}")
    print(f"Created: {os.path.relpath(p2, ROOT_DIR)} (max highlight len: {max(len(h) for h in HIGHLIGHTS)}/85 chars)")
    print(f"Created: {os.path.relpath(p3, ROOT_DIR)} (Abstract: {abs_wc}/250 words, Keywords: {len(KEYWORDS)}/7)")


if __name__ == "__main__":
    main()
