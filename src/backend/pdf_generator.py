import base64
import io
import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Preformatted, HRFlowable, PageBreak, Image
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from src.config.settings import PDF_SETTINGS, OUTPUT_DIR


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="H1", fontSize=PDF_SETTINGS["font_size_h1"],
        fontName="Helvetica-Bold", spaceAfter=12,
        textColor=colors.HexColor("#1a1a2e")
    ))
    styles.add(ParagraphStyle(
        name="H2", fontSize=PDF_SETTINGS["font_size_h2"],
        fontName="Helvetica-Bold", spaceAfter=8,
        textColor=colors.HexColor("#16213e")
    ))
    styles.add(ParagraphStyle(
        name="H3", fontSize=PDF_SETTINGS["font_size_h3"],
        fontName="Helvetica-Bold", spaceAfter=6,
        textColor=colors.HexColor("#0f3460")
    ))
    styles.add(ParagraphStyle(
        name="BodyText2", fontSize=PDF_SETTINGS["font_size_body"],
        fontName="Helvetica", spaceAfter=6, leading=16
    ))
    styles.add(ParagraphStyle(
        name="CodeBlock", fontSize=PDF_SETTINGS["font_size_code"],
        fontName="Courier", backColor=colors.HexColor("#f4f4f4"),
        leftIndent=10, rightIndent=10, spaceAfter=8,
        borderColor=colors.HexColor("#cccccc"), borderWidth=1,
        borderPadding=6, leading=14
    ))
    styles.add(ParagraphStyle(
        name="OutputBlock", fontSize=PDF_SETTINGS["font_size_code"],
        fontName="Courier", backColor=colors.HexColor("#eafaea"),
        leftIndent=10, rightIndent=10, spaceAfter=8,
        borderColor=colors.HexColor("#aaddaa"), borderWidth=1,
        borderPadding=6, leading=14
    ))
    styles.add(ParagraphStyle(
        name="ErrorBlock", fontSize=PDF_SETTINGS["font_size_code"],
        fontName="Courier", backColor=colors.HexColor("#fff0f0"),
        leftIndent=10, rightIndent=10, spaceAfter=8,
        borderColor=colors.HexColor("#ffaaaa"), borderWidth=1,
        borderPadding=6, leading=14
    ))
    return styles


def make_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(colors.HexColor("#444444"))
    canvas.drawString(PDF_SETTINGS["margin"], A4[1] - 30, "Notebook to PDF — AI Agent Report")
    canvas.line(PDF_SETTINGS["margin"], A4[1] - 35, A4[0] - PDF_SETTINGS["margin"], A4[1] - 35)
    canvas.line(PDF_SETTINGS["margin"], 40, A4[0] - PDF_SETTINGS["margin"], 40)
    canvas.drawCentredString(A4[0] / 2, 25, f"Page {doc.page}")
    canvas.restoreState()


def parse_markdown_cell(source: str, styles) -> list:
    elements = []
    for line in source.split("\n"):
        line = line.strip()
        if not line:
            elements.append(Spacer(1, 4))
        elif line.startswith("### "):
            elements.append(Paragraph(line[4:], styles["H3"]))
        elif line.startswith("## "):
            elements.append(Paragraph(line[3:], styles["H2"]))
        elif line.startswith("# "):
            elements.append(Paragraph(line[2:], styles["H1"]))
        else:
            line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
            line = re.sub(r"\*(.+?)\*", r"<i>\1</i>", line)
            line = re.sub(r"`(.+?)`", r"<font name='Courier'>\1</font>", line)
            elements.append(Paragraph(line, styles["BodyText2"]))
    return elements


def parse_code_cell(source: str, outputs: list, styles) -> list:
    elements = []
    elements.append(Paragraph("Code Cell", styles["H3"]))
    safe_code = source.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    elements.append(Preformatted(safe_code, styles["CodeBlock"]))

    for output in outputs:
        if output["kind"] == "text":
            elements.append(Paragraph("Output:", styles["H3"]))
            safe_out = output["content"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            elements.append(Preformatted(safe_out, styles["OutputBlock"]))

        elif output["kind"] == "error":
            elements.append(Paragraph("Error:", styles["H3"]))
            clean = re.sub(r"\x1b\[[0-9;]*m", "", output["content"])
            elements.append(Preformatted(clean[:1000], styles["ErrorBlock"]))

        elif output["kind"] == "image":
            elements.append(Paragraph("Output Image:", styles["H3"]))
            try:
                img_data = base64.b64decode(output["content"])
                img = Image(io.BytesIO(img_data), width=400, height=250)
                elements.append(img)
            except Exception:
                elements.append(Paragraph("[Image could not be rendered]", styles["BodyText2"]))

    elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
    elements.append(Spacer(1, 6))
    return elements


def generate_pdf(cells: list, output_filename: str) -> str:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    doc = SimpleDocTemplate(
        output_path, pagesize=A4,
        leftMargin=PDF_SETTINGS["margin"],
        rightMargin=PDF_SETTINGS["margin"],
        topMargin=60, bottomMargin=60
    )

    styles = build_styles()
    story = []

    story.append(Spacer(1, 60))
    story.append(Paragraph("Notebook Report", styles["H1"]))
    story.append(Paragraph("Generated by NB2PDF AI Agent", styles["BodyText2"]))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#1a1a2e")))
    story.append(PageBreak())

    for cell in cells:
        if cell["type"] == "markdown":
            story.extend(parse_markdown_cell(cell["source"], styles))
            story.append(Spacer(1, 6))
        elif cell["type"] == "code":
            story.extend(parse_code_cell(cell["source"], cell["outputs"], styles))

    doc.build(story, onFirstPage=make_header_footer, onLaterPages=make_header_footer)
    return output_path