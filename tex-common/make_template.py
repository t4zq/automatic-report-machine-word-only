"""
template.docx を生成するスクリプト。
myreport.cls に準拠した Word スタイルを設定する。
実行: uv run --with python-docx python make_template.py
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ---- ページ設定 ----
sec = doc.sections[0]
sec.page_height = Cm(29.7)
sec.page_width  = Cm(21.0)
sec.top_margin    = Cm(4.0)
sec.bottom_margin = Cm(2.5)
sec.left_margin   = Cm(1.6)
sec.right_margin  = Cm(1.6)

# 2カラム設定
sectPr = sec._sectPr
cols = OxmlElement("w:cols")
cols.set(qn("w:num"),   "2")
cols.set(qn("w:space"), "567")  # 10mm = 567 twips
cols.set(qn("w:equalWidth"), "1")
sectPr.append(cols)

def set_font(style, latin, eastasia, size_pt, bold=False, color=None):
    """スタイルにフォント・サイズ・太字・色を設定する"""
    f = style.font
    f.name  = latin
    f.size  = Pt(size_pt)
    f.bold  = bold
    if color:
        f.color.rgb = color
    rpr = style.element.get_or_add_rPr()
    existing = rpr.find(qn("w:rFonts"))
    if existing is not None:
        rpr.remove(existing)
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"),    latin)
    rFonts.set(qn("w:hAnsi"),    latin)
    rFonts.set(qn("w:eastAsia"), eastasia)
    rpr.append(rFonts)

def set_para_spacing(style, before_pt=0, after_pt=0, line_pt=None):
    """段落前後スペースと行間を設定する"""
    pPr = style.element.get_or_add_pPr()
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:before"), str(int(before_pt * 20)))
    spacing.set(qn("w:after"),  str(int(after_pt  * 20)))
    if line_pt:
        spacing.set(qn("w:line"),     str(int(line_pt * 20)))
        spacing.set(qn("w:lineRule"), "exact")
    pPr.append(spacing)

# ---- Normal（本文）----
normal = doc.styles["Normal"]
set_font(normal, "Times New Roman", "游明朝", 10.5)
set_para_spacing(normal, before_pt=0, after_pt=0, line_pt=16)

# ---- Heading 1 ----
h1 = doc.styles["Heading 1"]
set_font(h1, "Arial", "游ゴシック", 14, bold=True, color=RGBColor(0,0,0))
set_para_spacing(h1, before_pt=12, after_pt=3)

# ---- Heading 2 ----
h2 = doc.styles["Heading 2"]
set_font(h2, "Arial", "游ゴシック", 12, bold=True, color=RGBColor(0,0,0))
set_para_spacing(h2, before_pt=6, after_pt=2)

# ---- Heading 3 ----
h3 = doc.styles["Heading 3"]
set_font(h3, "Arial", "游ゴシック", 10.5, bold=True, color=RGBColor(0,0,0))
set_para_spacing(h3, before_pt=4, after_pt=0)

# ---- Caption スタイル（図・表キャプション）----
try:
    cap = doc.styles["Caption"]
except KeyError:
    cap = doc.styles.add_style("Caption", 1)
set_font(cap, "Times New Roman", "游明朝", 9)
cap_pPr = cap.element.get_or_add_pPr()
jc = OxmlElement("w:jc")
jc.set(qn("w:val"), "center")
cap_pPr.append(jc)

# ---- List Bullet ----
try:
    lb = doc.styles["List Bullet"]
    set_font(lb, "Times New Roman", "游明朝", 10.5)
    set_para_spacing(lb, before_pt=0, after_pt=0, line_pt=16)
except Exception:
    pass

# ---- サンプルコンテンツ（使い方のデモ）----
doc.add_heading("実験タイトル　実験レポート", level=0).alignment = WD_ALIGN_PARAGRAPH.CENTER

p_info = doc.add_paragraph()
p_info.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_info.add_run("氏名：〇〇　（学籍番号：〇〇）\n実験日：〇〇　提出日：〇〇")

doc.add_heading("1.　目的", level=1)
doc.add_paragraph("（ここに本文を入力）")

doc.add_heading("2.　原理", level=1)
doc.add_heading("2.1　〇〇", level=2)
doc.add_paragraph("（本文。数式 PNG は中央寄せで挿入し、式番号を右端に付ける。）")

doc.add_heading("3.　実験方法", level=1)
doc.add_paragraph("（本文）")

doc.add_heading("4.　使用器具", level=1)

# サンプル表
doc.add_paragraph("表1　使用器具一覧", style="Caption").alignment = WD_ALIGN_PARAGRAPH.LEFT
tbl = doc.add_table(rows=3, cols=3)
tbl.style = "Table Grid"
headers = ["器具名", "型番・仕様", "台数"]
for i, h in enumerate(headers):
    cell = tbl.rows[0].cells[i]
    cell.text = h
    for run in cell.paragraphs[0].runs:
        run.font.bold = True
        run.font.size = Pt(9)

doc.add_heading("5.　測定結果", level=1)
doc.add_heading("6.　考察", level=1)
doc.add_heading("7.　設問", level=1)
doc.add_heading("8.　参考文献", level=1)
doc.add_paragraph("[1] 著者名, 「書名」, 出版社, 年.", style="Normal")

# ---- 保存 ----
doc.save("template.docx")
print("Saved: template.docx")
print()
print("=== 体裁設定サマリ ===")
print("用紙: A4, 余白: 上40mm・下25mm・左右16mm, 2カラム (間隔10mm)")
print("本文: 游明朝/Times New Roman 10.5pt, 行間16pt固定")
print("H1: 游ゴシック 14pt Bold")
print("H2: 游ゴシック 12pt Bold")
print("H3: 游ゴシック 10.5pt Bold")
print("Caption: 游明朝 9pt")
