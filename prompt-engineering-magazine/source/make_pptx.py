# -*- coding: utf-8 -*-
import os, json, re, io
import pymupdf
from PIL import Image
from pptx import Presentation
from pptx.util import Mm, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OUT = os.path.join(os.path.dirname(__file__), "out")
runs = json.load(open(os.path.join(OUT, "textruns.json")))
art = pymupdf.open(os.path.join(OUT, "book_art.pdf"))
PXMM = 25.4 / 96
BLEED_PT = 3 / 25.4 * 72
FAM = {"cairo": "Cairo", "plex": "IBM Plex Sans Arabic", "mono": "JetBrains Mono"}
WNAME = {"Cairo": {900: "Cairo Black", 800: "Cairo ExtraBold", 600: "Cairo SemiBold"}, "IBM Plex Sans Arabic": {500: "IBM Plex Sans Arabic Medium", 600: "IBM Plex Sans Arabic SemiBold", 300: "IBM Plex Sans Arabic Light"}}

prs = Presentation()
prs.slide_width, prs.slide_height = Mm(210), Mm(297)
blank = prs.slide_layouts[6]
os.makedirs(os.path.join(OUT, "artpng"), exist_ok=True)

def fontspec(fam, w):
    f = FAM.get(fam.split(",")[0].strip().strip('"').lower(), "IBM Plex Sans Arabic")
    w = int(float(w))
    # map heavy weights to family names Windows/mac expose for static fonts; bold flag for 700
    name = WNAME.get(f, {}).get(w, f)
    bold = w >= 700 and name == f
    return name, bold

def rgb(c):
    m = re.findall(r"[\d.]+", c); return RGBColor(int(float(m[0])), int(float(m[1])), int(float(m[2])))

for pi, pg in enumerate(runs):
    s = prs.slides.add_slide(blank)
    page = art[pi]
    clip = pymupdf.Rect(BLEED_PT, BLEED_PT, page.rect.width - BLEED_PT, page.rect.height - BLEED_PT)
    pix = page.get_pixmap(dpi=200, clip=clip)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    f = os.path.join(OUT, "artpng", "a%02d.jpg" % (pi + 1)); im.save(f, quality=88)
    pic = s.shapes.add_picture(f, 0, 0, prs.slide_width, prs.slide_height)
    pic.name = "Artwork"
    for fr in pg["frames"]:
        x, y, w, h = fr["x"] * PXMM, fr["y"] * PXMM, fr["w"] * PXMM, fr["h"] * PXMM
        rtl = fr["dir"] == "rtl"; al = fr["align"]
        ext = 2.0
        if al == "center": x -= ext / 2; w += ext
        elif rtl and al in ("start", "right", "justify"): x -= ext; w += ext
        else: w += ext
        tb = s.shapes.add_textbox(Mm(x), Mm(y - .3), Mm(max(w, 3)), Mm(h + 1))
        tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.TOP
        bodyPr = tf._txBody.find(qn("a:bodyPr")); bodyPr.set("wrap", "square")
        p = tf.paragraphs[0]
        p.alignment = {"center": PP_ALIGN.CENTER, "left": PP_ALIGN.LEFT, "justify": PP_ALIGN.JUSTIFY}.get(al, PP_ALIGN.RIGHT if rtl else PP_ALIGN.LEFT)
        if al == "end": p.alignment = PP_ALIGN.LEFT if rtl else PP_ALIGN.RIGHT
        pPr = p._p.get_or_add_pPr()
        if rtl: pPr.set("rtl", "1")
        first = True; lh = None
        for r in fr["runs"]:
            if r.get("br"):
                p = tf.add_paragraph(); p.alignment = tf.paragraphs[0].alignment
                if rtl: p._p.get_or_add_pPr().set("rtl", "1")
                continue
            t = r["t"]
            if first: t = t.lstrip(); first = False
            if not t: continue
            name, bold = fontspec(r["fam"], r["w"])
            rn = p.add_run(); rn.text = t
            rn.font.size = Pt(r["sz"] * .75); rn.font.bold = bold; rn.font.name = name
            rPr = rn._r.get_or_add_rPr()
            cs = etree.SubElement(rPr, qn("a:cs")); cs.set("typeface", name)
            try: rn.font.color.rgb = rgb(r["col"])
            except Exception: pass
            if r["lh"].endswith("px"): lh = float(r["lh"][:-2]) * .75
        if lh:
            for pp in tf.paragraphs: pp.line_spacing = Pt(lh)
    # speaker notes: plain page text for search / accessibility
    s.notes_slide.notes_text_frame.text = "\n".join("".join(r.get("t", "\n") for r in fr["runs"]).strip() for fr in pg["frames"])

dst = os.path.join(OUT, "Prompt-Engineering-Magazine-Vertical.pptx")
prs.core_properties.title = "هندسة الأوامر"; prs.core_properties.author = "الأستاذ حمزة علي"
prs.save(dst)
print("pptx", dst, os.path.getsize(dst) // 1024 // 1024, "MB")
