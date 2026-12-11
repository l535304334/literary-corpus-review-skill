"""Typeset the reviewed fictional study into editable Word and PowerPoint files."""

import argparse
import csv
import json
from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt as WordPt, RGBColor as WordColor
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement as SlideElement
from pptx.util import Inches, Pt


PAPER = "F5F1E6"
INK = "182C2D"
TEAL = "315C59"
RUST = "9E422D"
MINT = "BFE1D2"
GRAY = "475958"
SERIF = "SimSun"
SANS = "Microsoft YaHei"


def word_report(study, output):
    doc = Document()
    doc.core_properties.title = "渡口练习｜研究报告"
    doc.core_properties.author = "Literary Corpus Review"
    doc.core_properties.last_modified_by = ""
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2.65)
    section.top_margin, section.bottom_margin = Cm(2.4), Cm(2.15)
    section.different_first_page_header_footer = True
    section.header.paragraphs[0].text = "渡口练习　　文学语料研究"
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer.add_run("拈雪庐·创作全景研究　/　")
    page = OxmlElement("w:fldSimple")
    page.set(qn("w:instr"), "PAGE")
    footer._p.append(page)

    for name, font, size, color in (
        ("Normal", SERIF, 12, INK), ("Title", SANS, 30, INK),
        ("Heading 1", SANS, 17, TEAL), ("Heading 2", SANS, 13, TEAL),
        ("Header", SANS, 9, GRAY), ("Footer", SANS, 9, GRAY),
    ):
        style = doc.styles[name]
        style.font.name, style.font.size = font, WordPt(size)
        style.font.color.rgb = WordColor.from_string(color)
        style.element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), font)
    normal = doc.styles["Normal"].paragraph_format
    normal.line_spacing = 1.40
    normal.space_after = WordPt(7)
    normal.widow_control = True

    cover = doc.add_paragraph("文学语料研究　／　公开虚构样本")
    cover.paragraph_format.space_before = WordPt(138)
    doc.add_heading("渡口练习", level=0)
    doc.add_paragraph("刻度、雨声与告示的可见性")
    doc.add_paragraph("佚舟　｜　三部作品、一个修订见证")
    doc.add_paragraph("拈雪庐·创作全景研究　v2.0.0")
    doc.add_page_break()

    source = (study / "report.md").read_text(encoding="utf-8-sig")
    for block in re.split(r"\n\s*\n", source.strip()):
        for line in block.splitlines():
            value = line.strip().replace("**", "").replace("`", "")
            if value.startswith("# "):
                doc.add_heading(value[2:], level=1)
            elif value.startswith(("## ", "### ")):
                if value == "## 增量怎样改变判断":
                    doc.add_page_break()
                doc.add_heading(value.lstrip("# ").strip(), level=2)
            elif value:
                doc.add_paragraph(value)

    doc.add_heading("图 1　物件与动作怎样改变可见性", level=2)
    relation_table = doc.add_table(rows=1, cols=3)
    relation_table.style = "Light Shading Accent 1"
    for cell, name in zip(relation_table.rows[0].cells, ("文本", "动作与结果", "依据")):
        cell.text = name
    for branch in BRANCHES:
        for cell, value in zip(relation_table.add_row().cells, branch):
            cell.text = value
    doc.add_paragraph("三个分支是篇内效果的比较，未推断共同的创作心理或因果机制。")
    doc.add_page_break()
    doc.add_heading("证据索引", level=1)
    doc.add_paragraph("位置按原文件的 UTF-8 正文计行，起始行为 1。")
    with (study / "evidence.csv").open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            locator = f"{row['id']}  ·  {Path(row['file']).name}  /  第 {row['line']} 行"
            entry = doc.add_paragraph()
            entry.paragraph_format.keep_together = True
            entry.paragraph_format.space_after = WordPt(4)
            entry.paragraph_format.line_spacing = 1.10
            entry.add_run(locator).bold = True
            entry.add_run("　" + row["quote"])
    doc.save(output / "report.docx")


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    shape.line.fill.background()


def rectangle(slide, x, y, w, h, color, kind=MSO_SHAPE.RECTANGLE):
    shape = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    fill(shape, color)
    return shape


def textbox(slide, value, x, y, w, h, size, color=INK, font=SANS, bold=False):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    for index, line in enumerate(value.split("\n")):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        run = paragraph.add_run()
        run.text = line
        run.font.name, run.font.size, run.font.bold = font, Pt(size), bold
        run.font.color.rgb = RGBColor.from_string(color)
        east_asian = SlideElement("a:ea")
        east_asian.set("typeface", font)
        run._r.get_or_add_rPr().append(east_asian)
    return box


BRANCHES = (
    ("《水尺》", "保留刻线 → 延后来年复察", "E09"),
    ("《雨布》", "拎布排水 → 空布与余响并存", "E12–E14"),
    ("《停航公告》", "门开纸背 → 当场暴露遮蔽", "E18、E22"),
)


def presentation(study, output):
    data = json.loads((study / "deck.json").read_text(encoding="utf-8-sig"))
    if len(data["slides"]) != 5:
        raise ValueError("Expected the five approved storyboard slides")
    ppt = Presentation()
    ppt.slide_width, ppt.slide_height = Inches(13.333), Inches(7.5)
    ppt.core_properties.title = data["title"]
    ppt.core_properties.author = "Literary Corpus Review"
    ppt.core_properties.last_modified_by = ""
    with (study / "evidence.csv").open(encoding="utf-8-sig", newline="") as stream:
        evidence = {row["id"]: row["quote"] for row in csv.DictReader(stream)}
    for index, content in enumerate(data["slides"]):
        slide = ppt.slides.add_slide(ppt.slide_layouts[6])
        dark = index in (0, 4)
        background = slide.background.fill
        background.solid()
        background.fore_color.rgb = RGBColor.from_string(INK if dark else PAPER)
        ink = PAPER if dark else INK
        accent = MINT if dark else TEAL
        title, quote, body, source, notes = (content[k] for k in ("title", "quote", "body", "source", "notes"))
        textbox(slide, "渡口练习　／　语料研究", .75, .52, 6, .32, 12, accent)
        if index == 0:
            # An abstract water mark gives the cover a material cue without implying measurements.
            rectangle(slide, 11.45, .75, 1.12, 5.9, TEAL)
            for tick in range(9):
                rectangle(slide, 11.67, 1.06 + tick * .56, .66 if tick % 3 == 0 else .32, .022, MINT)
            textbox(slide, title, .75, 1.45, 10.0, 1.48, 43, ink, SANS, True)
            textbox(slide, quote, .76, 3.39, 9.8, 1.07, 25, accent, SERIF)
            textbox(slide, body, .76, 4.83, 9.6, 1.4, 20, ink)
        else:
            textbox(slide, title, .75, 1.12, 11.78, 1.07, 34, ink, SANS, True)
            if index == 1:
                for x, color, label, excerpt in (
                    (.75, "E7E1D3", "2018 初作　E03", evidence["E03"]),
                    (6.86, TEAL, "2021 修订　E09", quote),
                ):
                    foreground = INK if x < 1 else PAPER
                    rectangle(slide, x, 2.34, 5.71, 2.01, color)
                    textbox(slide, label, x + .24, 2.57, 5.2, .38, 13, foreground)
                    textbox(slide, excerpt, x + .24, 3.13, 5.2, .88, 25, foreground, SERIF)
                textbox(slide, body, .76, 4.81, 11.74, 1.19, 23, ink)
            elif index == 2:
                textbox(slide, quote, .82, 2.55, 11.25, 1.65, 34, TEAL, SERIF)
                textbox(slide, body, .84, 4.62, 10.45, 1.46, 21, ink)
            elif index == 3:
                rectangle(slide, 8.18, 2.43, 4.37, 2.47, RUST)
                textbox(slide, quote, 8.52, 3.23, 3.60, 1.19, 25, PAPER, SERIF)
                textbox(slide, body, .78, 2.98, 6.87, 2.31, 25, ink)
            else:
                textbox(slide, "物件与动作改变可见性", .76, 2.13, 11.55, .55, 22, accent)
                rectangle(slide, 6.66, 2.80, .024, .63, MINT)
                rectangle(slide, 2.63, 3.39, 8.09, .025, MINT)
                for branch_index, (name, mechanism, ids) in enumerate(BRANCHES):
                    x = .75 + 4.04 * branch_index
                    rectangle(slide, x + 1.76, 3.40, .24, .61, MINT, MSO_SHAPE.DOWN_ARROW)
                    rectangle(slide, x, 4.14, 3.78, 1.79, RUST if branch_index == 2 else TEAL)
                    textbox(slide, name, x + .18, 4.34, 3.41, .36, 19, PAPER, SANS, True)
                    textbox(slide, mechanism, x + .18, 4.92, 3.41, .46, 16, PAPER)
                    textbox(slide, ids, x + .18, 5.46, 3.41, .31, 12, PAPER)
                notes = f"引文：{quote}\n{body}\n{notes}"
        textbox(slide, source.replace("corpus/", ""), .75, 6.62, 11.2, .61, 13, accent)
        textbox(slide, f"{index + 1:02d}", 12.0, 6.68, .58, .38, 13, accent)
        slide.notes_slide.notes_text_frame.text = notes
    ppt.save(output / "briefing.pptx")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", type=Path, help="Directory with reviewed report, ledger and deck.json")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    word_report(args.study, args.output)
    presentation(args.study, args.output)


if __name__ == "__main__":
    main()
