# -*- coding: utf-8 -*-
import os, re, pickle, json, subprocess
import pymupdf
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = os.path.join(os.path.dirname(__file__), "out")
pages = pickle.load(open(os.path.join(OUT, "pages.pkl"), "rb"))
FIGDIR = os.path.join(OUT, "figs")
PGDIR = os.path.join(OUT, "pagepng"); os.makedirs(PGDIR, exist_ok=True)
pdf = pymupdf.open(os.path.join(OUT, "book.pdf"))

BODY, HEAD, MONO = "IBM Plex Sans Arabic", "Cairo", "JetBrains Mono"
INK, VIO, LIME = "120E2A", "6B2BFF", "C6F432"
ACC = {0: "5E7A00", 1: "6B2BFF", 2: "FF5A47", 3: "0A86A8", 4: "B36A00", 5: "FF3D9A", 6: "0C946A", 7: "5E7A00", 8: "6B2BFF"}
ACCBG = {0: "C6F432", 1: "6B2BFF", 2: "FF5A47", 3: "16C5F0", 4: "FFB21E", 5: "FF3D9A", 6: "2EE6A6", 7: "C6F432", 8: "6B2BFF"}
ACCINK = {0: INK, 1: "FFFFFF", 2: "FFFFFF", 3: INK, 4: INK, 5: "FFFFFF", 6: INK, 7: INK, 8: "FFFFFF"}

doc = Document()

def set_fonts(rpr_parent, font, size=None, bold=None, color=None):
    rPr = rpr_parent
    f = rPr.find(qn("w:rFonts"))
    if f is None:
        f = OxmlElement("w:rFonts"); rPr.insert(0, f)
    for k in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        f.set(qn(k), font)
    if size:
        for tag in ("w:sz", "w:szCs"):
            e = OxmlElement(tag); e.set(qn("w:val"), str(int(size * 2))); rPr.append(e)
    if bold:
        for tag in ("w:b", "w:bCs"):
            rPr.append(OxmlElement(tag))
    if color:
        e = OxmlElement("w:color"); e.set(qn("w:val"), color); rPr.append(e)

def rtl_par(p, align="right", space_after=4, line=1.5):
    pPr = p._p.get_or_add_pPr()
    pPr.insert(0, OxmlElement("w:bidi"))
    p.alignment = {"right": WD_ALIGN_PARAGRAPH.RIGHT, "center": WD_ALIGN_PARAGRAPH.CENTER, "justify": WD_ALIGN_PARAGRAPH.JUSTIFY, "left": WD_ALIGN_PARAGRAPH.LEFT}[align]
    # note: in a bidi paragraph Word's "right" is the start side
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line
    return p

def run(p, text, font=BODY, size=10.5, bold=False, color=None, hl=None, rtl=True):
    r = p.add_run(text)
    rPr = r._r.get_or_add_rPr()
    set_fonts(rPr, font, size, bold, color)
    if hl:
        sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hl); rPr.append(sh)
    if rtl:
        rPr.append(OxmlElement("w:rtl"))
    return r

def md_runs(p, s, font=BODY, size=10.5, color=None, bold=False):
    # **bold**, ==highlight==, `latin`, [placeholder]
    tokens = re.split(r"(\*\*.+?\*\*|==.+?==|`.+?`|\[[^\]]+\])", s)
    for tk in tokens:
        if not tk: continue
        if tk.startswith("**"):
            md_runs(p, tk[2:-2], font, size, color, True)
        elif tk.startswith("=="):
            run(p, tk[2:-2], font, size, True if bold else bold, color, hl=LIME)
        elif tk.startswith("`"):
            run(p, tk[1:-1], MONO, size * .9, True, VIO, rtl=False)
        elif tk.startswith("[") and tk.endswith("]"):
            run(p, tk, font, size, True, VIO, hl="EFE9FF")
        else:
            run(p, tk, font, size, bold, color)

def para(text, font=BODY, size=10.5, color=None, bold=False, align="justify", after=4, line=1.5, container=None):
    p = (container or doc).add_paragraph()
    rtl_par(p, align, after, line)
    md_runs(p, text, font, size, color, bold)
    return p

def table_rtl(t):
    tblPr = t._tbl.tblPr
    tblPr.append(OxmlElement("w:bidiVisual"))

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill); tcPr.append(sh)

def cell_margins(cell, mm=3):
    tcPr = cell._tc.get_or_add_tcPr(); mar = OxmlElement("w:tcMar")
    for side in ("top", "bottom", "start", "end", "left", "right"):
        e = OxmlElement("w:" + side); e.set(qn("w:w"), str(int(mm * 56.7))); e.set(qn("w:type"), "dxa"); mar.append(e)
    tcPr.append(mar)

def borders(t, color="120E2A", sz=8):
    tblPr = t._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + side); e.set(qn("w:val"), "single" if color else "nil"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), color or "auto"); b.append(e)
    tblPr.append(b)

def box(fill, border=None):
    t = doc.add_table(rows=1, cols=1); table_rtl(t); borders(t, border, 10)
    c = t.cell(0, 0); shade(c, fill); cell_margins(c, 3.5)
    c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
    return t, c

def spacer(pt=6):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = Pt(pt)
    run(p, "", size=2)

def page_png(num, dpi=170):
    f = os.path.join(PGDIR, "p%02d.png" % num)
    if not os.path.exists(f):
        pdf[num - 1].get_pixmap(dpi=dpi).save(f)
    return f

# ---------------------------------------------------------- document setup
st = doc.styles["Normal"]
set_fonts(st.element.get_or_add_rPr(), BODY, 10.5)
for s in ("Heading 1", "Heading 2", "Heading 3"):
    e = doc.styles[s].element.get_or_add_rPr(); set_fonts(e, HEAD)

def setup_section(sec, full=False):
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    if full:
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(0)
        sec.header_distance = sec.footer_distance = Mm(0)
    else:
        sec.top_margin, sec.bottom_margin = Mm(18), Mm(16)
        sec.left_margin = sec.right_margin = Mm(17)
    sp = sec._sectPr
    if sp.find(qn("w:bidi")) is None:
        sp.append(OxmlElement("w:bidi"))

first = True
def new_section(full):
    global first
    if first:
        sec = doc.sections[0]; first = False
    else:
        sec = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_section(sec, full)
    return sec

def full_image(num):
    new_section(True)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
    p.add_run().add_picture(page_png(num), width=Mm(209.5), height=Mm(296.3))

# mini svgs (library) -> png via playwright
minis = []
for pg in pages:
    for b in pg["doc"]:
        if b["kind"] == "fig" and b.get("svg"):
            b["mid"] = "mini%d" % len(minis); minis.append((b["mid"], b["svg"]))
if minis:
    os.makedirs(FIGDIR, exist_ok=True)
    h = "<html><body style='margin:0'>" + "".join('<div id="%s" style="width:200px;height:200px;display:inline-block">%s</div>' % (i, s.replace('class="ill"', 'class="ill" width="200" height="200"')) for i, s in minis) + "</body></html>"
    open(os.path.join(OUT, "minis.html"), "w").write(h)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});"
          "await p.goto('file://%s');for(const id of %s){await (await p.$('#'+id)).screenshot({path:'%s/'+id+'.png'})}await b.close()})();") % (
        os.path.join(OUT, "minis.html"), json.dumps([i for i, _ in minis]), FIGDIR)
    open(os.path.join(OUT, "minis.js"), "w").write(js)
    subprocess.run(["node", os.path.join(OUT, "minis.js")], check=True)

# ---------------------------------------------------------- blocks
def fig(b, width_mm=170):
    fid = b.get("mid") or b.get("id")
    f = os.path.join(FIGDIR, "%s.png" % fid)
    if not fid or not os.path.exists(f): return
    from PIL import Image
    im = Image.open(f); w, h = im.size
    wmm = min(width_mm, 170)
    if h / w * wmm > 200: wmm = 200 * w / h
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(2)
    r = p.add_run().add_picture(f, width=Mm(wmm))
    try:  # alt text
        docPr = r._inline.docPr; docPr.set("descr", b.get("alt") or b.get("cap") or "")
    except Exception: pass
    if b.get("cap"):
        para("▲ " + b["cap"], HEAD, 8.5, "7F7899", True, "center", 8)

def render_block(b, ch):
    k = b["kind"]; acc = ACC[ch]
    if k == "kick":
        para("▬ " + b["text"], HEAD, 9, acc, True, "right", 1)
    elif k == "h1":
        p = para(b["text"], HEAD, 26, INK, True, "right", 6, 1.15); p.style = doc.styles["Heading 1"]
        for r in p.runs: set_fonts(r._r.get_or_add_rPr(), HEAD, 26, True, INK)
    elif k == "h2":
        p = para(b["text"], HEAD, 17, INK, True, "right", 5, 1.2); p.style = doc.styles["Heading 2"]
        for r in p.runs: set_fonts(r._r.get_or_add_rPr(), HEAD, 17, True, INK)
    elif k == "h3":
        p = para(b["text"], HEAD, 12.5, acc, True, "right", 3, 1.3); p.style = doc.styles["Heading 3"]
        for r in p.runs: set_fonts(r._r.get_or_add_rPr(), HEAD, 12.5, True, acc)
    elif k == "p":
        sz = {"lead": 12, "big": 13}.get(b.get("cls"), 10.5)
        para(b["text"], BODY, sz, INK, False, "justify", 5, 1.6)
    elif k == "bul":
        for it in b["items"]:
            p = para("◆  " + it, BODY, 10.5, INK, False, "right", 2, 1.5)
            p.paragraph_format.right_indent = Mm(3)
    elif k == "prompt":
        kind = b.get("pkind", "strong")
        head_fill = {"weak": "B9B3CC", "strong": INK, "acc": ACCBG[ch], "neutral": INK}[kind]
        head_ink = INK if kind == "acc" and ACCINK[ch] == INK else "FFFFFF"
        t = doc.add_table(rows=2, cols=1); table_rtl(t); borders(t, "B9B3CC" if kind == "weak" else INK, 12)
        c0, c1 = t.cell(0, 0), t.cell(1, 0)
        for c in (c0, c1): cell_margins(c, 2.6); c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
        shade(c0, head_fill); shade(c1, "FFFFFF" if kind != "weak" else "F7F6FA")
        tag = {"weak": "قبل", "strong": "بعد ✓", "acc": "انسخ وعدّل", "neutral": "جرّبه"}[kind]
        p = c0.add_paragraph(); rtl_par(p, "right", 0, 1.2); run(p, "● ● ●   ", HEAD, 8, False, "FF5A47"); run(p, b["label"] + "  ", HEAD, 9.5, True, head_ink); run(p, "[" + tag + "]", HEAD, 8.5, True, LIME if head_fill == INK else head_ink)
        for line in b["text"].split("\n"):
            para(line, BODY, 10.5, "5E587A" if kind == "weak" else INK, False, "right", 2, 1.55, container=c1)
        if b.get("note"):
            para(b["note"], BODY, 9, "6A6487", False, "right", 1, 1.4, container=c1)
        spacer(8)
    elif k == "fig":
        fig(b, 32 if b.get("mid") else 170)
    elif k == "call":
        cls = b.get("cls") or "soft"
        fill = {"soft": "ECE7FF", "lime": LIME, "ink": INK, "acc": ACCBG[ch], "line": "FFFFFF"}.get(cls.split()[0], "ECE7FF")
        ink = "FFFFFF" if fill == INK else INK
        t, c = box(fill)
        if b.get("title"):
            para(b["title"], HEAD, 12, LIME if fill == INK else ink, True, "right", 2, 1.3, container=c)
        if b.get("text"):
            for ln in b["text"].split("\n"):
                para(ln, BODY, 10, ink, False, "justify", 2, 1.5, container=c)
        for it in b.get("items") or []:
            para("◆  " + it, BODY, 10, ink, False, "right", 1, 1.45, container=c)
        spacer(8)
    elif k == "gold":
        t, c = box(INK)
        para(b["title"], HEAD, 10, INK, True, "right", 3, 1.2, container=c).runs[0]._r.get_or_add_rPr()
        cp = c.paragraphs[-1]
        for r in cp.runs:
            sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), LIME); r._r.get_or_add_rPr().append(sh)
        for ln in b["text"].split("\n"):
            para(ln, HEAD, 13, "FFFFFF", True, "right", 2, 1.6, container=c)
        spacer(8)
    elif k == "table":
        head, rows = b["head"], b["rows"]
        t = doc.add_table(rows=1 + len(rows), cols=len(head)); table_rtl(t); borders(t, "D9D3EA", 6)
        for j, hd in enumerate(head):
            c = t.cell(0, j); shade(c, ACCBG[ch] if j == 0 else INK); cell_margins(c, 2)
            c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
            para(hd, HEAD, 10, ACCINK[ch] if j == 0 else "FFFFFF", True, "right", 0, 1.3, container=c)
        for i, r_ in enumerate(rows):
            for j, v in enumerate(r_):
                c = t.cell(i + 1, j); cell_margins(c, 2)
                if j == 0: shade(c, "F6F3FD")
                c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
                para(v, HEAD if j == 0 else BODY, 9.8, INK, j == 0, "right", 0, 1.4, container=c)
        spacer(8)
    elif k == "sum":
        t, c = box(ACCBG[ch])
        ink = ACCINK[ch]
        para("★ " + b["title"], HEAD, 14, ink, True, "right", 3, 1.2, container=c)
        for it in b["items"]:
            para("✓  " + it, BODY, 10, ink, False, "right", 2, 1.5, container=c)
        spacer(8)
    elif k == "ex":
        t, c = box("FFFFFF", INK)
        para("✎ " + b["title"], HEAD, 12.5, VIO, True, "right", 3, 1.2, container=c)
        if b.get("intro"): para(b["intro"], BODY, 10, INK, False, "right", 2, 1.5, container=c)
        for i, it in enumerate(b["items"]):
            para("%d.  %s" % (i + 1, it), BODY, 10, INK, False, "right", 2, 1.5, container=c)
        spacer(8)
    elif k == "steps":
        for it in b["items"]:
            p = para("■ " + it[0], HEAD, 11, acc, True, "right", 1, 1.3)
            para(it[1], BODY, 10.3, INK, False, "justify", 2, 1.5)
            if len(it) > 2 and it[2]:
                para("مثال: " + it[2], BODY, 9.6, "4A4468", False, "right", 4, 1.4)
    elif k == "toc":
        para("فهرس المحتويات", HEAD, 28, INK, True, "right", 8, 1.2)
        t = doc.add_table(rows=len(b["items"]), cols=2); table_rtl(t); borders(t, "E3DDF0", 4)
        for i, (lab, ti, sub) in enumerate(b["items"]):
            c0, c1 = t.cell(i, 0), t.cell(i, 1); shade(c0, ACCBG[i] if i in ACCBG else LIME); cell_margins(c0, 2); cell_margins(c1, 2)
            for c in (c0, c1): c.paragraphs[0]._p.getparent().remove(c.paragraphs[0]._p)
            c0.width = Mm(35); c1.width = Mm(140)
            para(lab, HEAD, 10, ACCINK.get(i, INK), True, "center", 0, 1.2, container=c0)
            para(ti, HEAD, 12.5, INK, True, "right", 0, 1.3, container=c1); para(sub, BODY, 9.5, "5E587A", False, "right", 0, 1.3, container=c1)

# ---------------------------------------------------------- build
prev_full = None
for pg in pages:
    if pg["doc_image"]:
        full_image(pg["num"]); prev_full = True
        continue
    if prev_full is not False:
        new_section(False); prev_full = False
    elif pg["kind"] == "toc":
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    if pg["ch"] == 8:  # conclusion on its own page
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    for b in pg["doc"]:
        render_block(b, pg["ch"])

dst = os.path.join(OUT, "Prompt-Engineering-Magazine.docx")
core = doc.core_properties; core.title = "هندسة الأوامر — الدليل العملي لهندسة الأوامر في الذكاء الاصطناعي للمبتدئين"; core.author = "الأستاذ حمزة علي"; core.language = "ar"
doc.save(dst)
print("docx", dst, os.path.getsize(dst) // 1024, "KB")
