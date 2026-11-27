#!/usr/bin/env python3
"""
scripts/export_to_word.py
-------------------------
Converts all root Markdown deliverables in the project into formatted
Microsoft Word (.docx) documents inside `word_exports/`.
Handles headings, Markdown tables, fenced code/ASCII blocks, lists,
horizontal rules, and inline bold/italic/code formatting.
"""

import os
import re
import glob
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT_DIR, "word_exports")

INLINE_TOKEN_RE = re.compile(
    r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))"
)


def set_cell_shading(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="DDDDDD"/>'
        "</w:tblBorders>"
    )
    tblPr.append(borders)


def add_paragraph_bottom_border(paragraph, color="D0D7DE"):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="6" w:space="4" w:color="{color}"/>'
        "</w:pBdr>"
    )
    pPr.append(pBdr)


def set_paragraph_shading(paragraph, hex_color="F6F8FA"):
    pPr = paragraph._p.get_or_add_pPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    pPr.append(shd)


def add_page_number_footer(doc):
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run_pre = p.add_run("Strona ")
    run_pre.font.size = Pt(8.5)
    run_pre.font.color.rgb = RGBColor(120, 120, 120)

    fldSimple = OxmlElement("w:fldSimple")
    fldSimple.set(qn("w:instr"), "PAGE")
    p._p.append(fldSimple)


def add_formatted_runs(paragraph, text, base_size=10.5, base_color=None):
    # Clean HTML line breaks used inside markdown tables
    text = text.replace("<br>", "\n").replace("<br/>", "\n")
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos : m.start()])
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            r.bold = True
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        elif tok.startswith("*") and tok.endswith("*"):
            r = paragraph.add_run(tok[1:-1])
            r.italic = True
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
        elif tok.startswith("`") and tok.endswith("`"):
            r = paragraph.add_run(tok[1:-1])
            r.font.name = "Consolas"
            r.font.size = Pt(max(8.5, base_size - 1.0))
            if base_color:
                r.font.color.rgb = base_color
        elif tok.startswith("[") and "](" in tok:
            label = tok[1 : tok.index("](")]
            r = paragraph.add_run(label)
            r.font.size = Pt(base_size)
            if base_color:
                r.font.color.rgb = base_color
            else:
                r.font.color.rgb = RGBColor(20, 80, 160)
        pos = m.end()

    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.font.size = Pt(base_size)
        if base_color:
            r.font.color.rgb = base_color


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


def convert_markdown_to_docx(md_path, docx_path):
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.75)
        sec.bottom_margin = Inches(0.75)
        sec.left_margin = Inches(0.75)
        sec.right_margin = Inches(0.75)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(10.5)
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.line_spacing = 1.15

    add_page_number_footer(doc)

    i = 0
    n = len(lines)
    in_code = False
    code_lines = []

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Fenced code blocks / ASCII diagrams
        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_lines = []
            else:
                in_code = False
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(6)
                p.paragraph_format.line_spacing = 1.0
                set_paragraph_shading(p, "F4F6F8")
                r = p.add_run("\n".join(code_lines))
                r.font.name = "Consolas"
                r.font.size = Pt(7.8)
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        # Blank lines
        if stripped == "":
            i += 1
            continue

        # Horizontal rules
        if re.match(r"^-{3,}$", stripped) or re.match(r"^\*{3,}$", stripped):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(4)
            add_paragraph_bottom_border(p)
            i += 1
            continue

        # Headings
        h_match = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if h_match:
            level = len(h_match.group(1))
            title_text = h_match.group(2).strip()
            h = doc.add_heading(level=min(level, 4))
            h.paragraph_format.space_before = Pt(12 if level <= 2 else 8)
            h.paragraph_format.space_after = Pt(4)
            color = RGBColor(20, 58, 99) if level <= 2 else RGBColor(40, 80, 120)
            size = {1: 17, 2: 14, 3: 12, 4: 11}[level]
            add_formatted_runs(h, title_text, base_size=size, base_color=color)
            i += 1
            continue

        # Markdown tables
        if stripped.startswith("|") and i + 1 < n and is_table_separator(lines[i + 1]):
            headers = parse_table_row(line)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(parse_table_row(lines[i]))
                i += 1

            num_cols = max([len(headers)] + [len(r) for r in rows])
            tbl = doc.add_table(rows=1 + len(rows), cols=num_cols)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl)

            # Header row
            hdr_cells = tbl.rows[0].cells
            for c_idx in range(num_cols):
                txt = headers[c_idx] if c_idx < len(headers) else ""
                set_cell_shading(hdr_cells[c_idx], "1F4E79")
                p = hdr_cells[c_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                add_formatted_runs(
                    p,
                    f"**{txt}**" if not txt.startswith("**") else txt,
                    base_size=9.0,
                    base_color=RGBColor(255, 255, 255),
                )

            # Body rows
            for r_idx, row_data in enumerate(rows):
                row_cells = tbl.rows[r_idx + 1].cells
                bg = "F7F9FC" if r_idx % 2 == 1 else "FFFFFF"
                for c_idx in range(num_cols):
                    txt = row_data[c_idx] if c_idx < len(row_data) else ""
                    if bg != "FFFFFF":
                        set_cell_shading(row_cells[c_idx], bg)
                    p = row_cells[c_idx].paragraphs[0]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    add_formatted_runs(p, txt, base_size=8.8)

            spacer = doc.add_paragraph()
            spacer.paragraph_format.space_after = Pt(2)
            continue

        # Blockquotes
        if stripped.startswith(">"):
            quote_text = stripped.lstrip(">").strip()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.space_after = Pt(4)
            set_paragraph_shading(p, "F0F4F8")
            add_formatted_runs(p, quote_text, base_size=10.0)
            i += 1
            continue

        # Unordered lists
        ul_match = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        if ul_match:
            indent_spaces = len(ul_match.group(1))
            item_text = ul_match.group(2).strip()
            p = doc.add_paragraph(style="List Bullet")
            if indent_spaces >= 2:
                p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.space_after = Pt(2.5)
            add_formatted_runs(p, item_text, base_size=10.0)
            i += 1
            continue

        # Ordered lists
        ol_match = re.match(r"^(\s*)\d+\.\s+(.*)$", line)
        if ol_match:
            indent_spaces = len(ol_match.group(1))
            item_text = ol_match.group(2).strip()
            p = doc.add_paragraph(style="List Number")
            if indent_spaces >= 2:
                p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.space_after = Pt(2.5)
            add_formatted_runs(p, item_text, base_size=10.0)
            i += 1
            continue

        # Display math block $$...$$
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(stripped[2:-2].strip())
            r.italic = True
            r.font.size = Pt(10.0)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        add_formatted_runs(p, stripped, base_size=10.5)
        i += 1

    doc.save(docx_path)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    md_files = sorted(glob.glob(os.path.join(ROOT_DIR, "*.md")))
    for md_path in md_files:
        base = os.path.splitext(os.path.basename(md_path))[0]
        out_path = os.path.join(OUT_DIR, f"{base}.docx")
        convert_markdown_to_docx(md_path, out_path)
        size_kb = os.path.getsize(out_path) / 1024.0
        print(f"Exported: {os.path.relpath(out_path, ROOT_DIR)} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
