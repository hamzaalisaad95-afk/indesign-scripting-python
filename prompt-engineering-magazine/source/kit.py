# -*- coding: utf-8 -*-
"""Page kit: CSS + HTML components. Each component also records a 'doc' block for Word export."""
import html, re
from ill import *

FONT_DIR = "file://" + __import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "fonts"))

CHAP = {  # chapter accents
    0: ("#C6F432", "#120E2A", "مقدمة الكتاب"),
    1: ("#6B2BFF", "#FFFFFF", "الفصل الأول"),
    2: ("#FF5A47", "#FFFFFF", "الفصل الثاني"),
    3: ("#16C5F0", "#120E2A", "الفصل الثالث"),
    4: ("#FFB21E", "#120E2A", "الفصل الرابع"),
    5: ("#FF3D9A", "#FFFFFF", "الفصل الخامس"),
    6: ("#2EE6A6", "#120E2A", "الفصل السادس"),
    7: ("#C6F432", "#120E2A", "الفصل السابع"),
    8: ("#6B2BFF", "#FFFFFF", "خاتمة الكتاب"),
}

def esc(s):
    return html.escape(s, quote=False)

def md(s):
    """tiny inline markup: **bold**, ==highlight==, `latin`"""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"==(.+?)==", r'<mark>\1</mark>', s)
    s = re.sub(r"`(.+?)`", r'<span class="lat">\1</span>', s)
    return s

def plain(s):
    return re.sub(r"\*\*|==|`", "", s)

CSS = r"""
@font-face{font-family:Cairo;src:url(FD/Cairo-400.ttf);font-weight:400}
@font-face{font-family:Cairo;src:url(FD/Cairo-600.ttf);font-weight:600}
@font-face{font-family:Cairo;src:url(FD/Cairo-700.ttf);font-weight:700}
@font-face{font-family:Cairo;src:url(FD/Cairo-800.ttf);font-weight:800}
@font-face{font-family:Cairo;src:url(FD/Cairo-900.ttf);font-weight:900}
@font-face{font-family:Plex;src:url(FD/IBMPlexSansArabic-300.ttf);font-weight:300}
@font-face{font-family:Plex;src:url(FD/IBMPlexSansArabic-400.ttf);font-weight:400}
@font-face{font-family:Plex;src:url(FD/IBMPlexSansArabic-500.ttf);font-weight:500}
@font-face{font-family:Plex;src:url(FD/IBMPlexSansArabic-600.ttf);font-weight:600}
@font-face{font-family:Plex;src:url(FD/IBMPlexSansArabic-700.ttf);font-weight:700}
@font-face{font-family:Mono;src:url(FD/JetBrainsMono-400.ttf);font-weight:400}
@font-face{font-family:Mono;src:url(FD/JetBrainsMono-700.ttf);font-weight:700}
:root{--ink:#120E2A;--paper:#FBF8F2;--vio:#6B2BFF;--lime:#C6F432;--coral:#FF5A47;--cyan:#16C5F0;--amber:#FFB21E;--pink:#FF3D9A;--mint:#2EE6A6;--sky:#ECE7FF;--line:#E6E0F2;--b:BLEEDmm}
@page{size:calc(210mm + 2*var(--b)) calc(297mm + 2*var(--b));margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#555}
body{font-family:Plex,sans-serif;color:var(--ink);direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{width:calc(210mm + 2*var(--b));height:calc(297mm + 2*var(--b));position:relative;overflow:hidden;background:var(--paper);page-break-after:always;break-after:page}
.page{position:absolute;top:var(--b);right:var(--b);width:210mm;height:297mm;padding:20mm 16mm 18mm 16mm;display:flex;flex-direction:column}
.full{position:absolute;inset:0}
.dark .sheet,.sheet.dark{background:var(--ink);color:#fff}
/* running head */
.rh{position:absolute;top:8mm;right:16mm;left:16mm;display:flex;justify-content:space-between;align-items:center;font:700 7.5pt Cairo;letter-spacing:.2px;color:#8A84A3}
.rh .tag{display:inline-flex;align-items:center;gap:2mm}
.rh .tag i{display:inline-block;width:7mm;height:2.2mm;border-radius:2mm;background:var(--acc)}
.rh .brand{font-family:Mono;font-weight:700;color:#B3AEC8;font-size:7pt;direction:ltr}
.folio{position:absolute;bottom:7mm;left:16mm;font:900 11pt Cairo;color:var(--ink);display:flex;align-items:center;gap:2mm}
.folio b{display:inline-grid;place-items:center;min-width:9mm;height:9mm;border-radius:50%;background:var(--acc);color:var(--acc-ink);font-size:9.5pt}
.foot-note{position:absolute;bottom:8.5mm;right:16mm;font:600 7pt Cairo;color:#A49FB8}
.sidebar{position:absolute;top:0;bottom:0;right:0;width:4.5mm;background:var(--acc)}
/* type */
.kick{font:800 8.5pt Cairo;color:var(--acc-dk);letter-spacing:.3px;display:flex;align-items:center;gap:2mm;margin-bottom:1.5mm}
.kick:before{content:"";width:6mm;height:1.2mm;background:var(--acc);border-radius:1mm}
h1{font:900 30pt/1.15 Cairo;letter-spacing:-.3px;margin-bottom:3mm}
h2{font:900 19pt/1.25 Cairo;margin:1mm 0 2.5mm}
h2 .num{display:inline-grid;place-items:center;width:10mm;height:10mm;border-radius:3mm;background:var(--ink);color:var(--lime);font:900 13pt Cairo;margin-left:2.5mm;vertical-align:2px}
h3{font:800 12.5pt/1.4 Cairo;margin:2mm 0 1.5mm}
p{font-size:10.6pt;line-height:1.85;margin-bottom:2.2mm;text-align:justify}
p.lead{font:500 12pt/1.8 Plex;color:#2B2547}
p.big{font:600 13.5pt/1.75 Plex}
b{font-weight:700}
mark{background:#E4FBA8;color:inherit;padding:.2mm 1mm;border-radius:1mm;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.lat{white-space:nowrap;font-family:Mono;font-size:.86em;direction:ltr;unicode-bidi:isolate;color:var(--vio);font-weight:700}
.dark .lat,.sheet.dark .lat{color:var(--lime)}
ul.bul{list-style:none;margin:1mm 0 2mm}
ul.bul li{position:relative;padding-right:6mm;font-size:10.5pt;line-height:1.75;margin-bottom:1.4mm}
ul.bul li:before{content:"";position:absolute;right:0;top:2.2mm;width:2.6mm;height:2.6mm;border-radius:1mm;background:var(--acc);transform:rotate(45deg)}
.grow{flex:1}
.row{display:flex;gap:6mm;align-items:stretch}
.row>*{min-width:0}
.col{display:flex;flex-direction:column;gap:3mm}
.c1{flex:1}.c2{flex:2}.c3{flex:3}
.mt2{margin-top:2mm}.mt4{margin-top:4mm}.mt6{margin-top:6mm}.mb2{margin-bottom:2mm}.mb4{margin-bottom:4mm}
/* figure */
.fig{position:relative;border-radius:5mm;overflow:hidden}
.fig svg.ill{display:block;width:100%;height:100%}
svg.ill,svg.ico{direction:ltr}
.gold mark{color:#120E2A;background:#C6F432;-webkit-box-decoration-break:clone;padding:0 1mm;border-radius:1mm}
.cap{font:700 7.8pt Cairo;color:#7F7899;margin-top:1.4mm;display:flex;gap:1.5mm;align-items:center}
.cap:before{content:"▲";color:var(--acc);font-size:6pt}
/* prompt card */
.prompt{border-radius:4.5mm;background:#fff;border:.6mm solid var(--ink);box-shadow:1.6mm 1.6mm 0 var(--ink);overflow:hidden;margin:1mm 0 3mm 1.6mm}
.prompt .bar{display:flex;align-items:center;justify-content:space-between;background:var(--ink);color:#fff;padding:1.6mm 3.5mm;font:800 8.4pt Cairo}
.prompt .bar .dots{display:flex;gap:1.3mm;direction:ltr}
.prompt .bar .dots i{width:2.2mm;height:2.2mm;border-radius:50%;display:block}
.prompt .bar .lbl{display:flex;align-items:center;gap:2mm}
.prompt .bar .lbl em{white-space:nowrap;font-style:normal;background:var(--lime);color:var(--ink);border-radius:2mm;padding:.2mm 2mm;font-size:7.6pt}
.prompt .body{padding:3mm 4mm 3.2mm;font:500 10.4pt/1.85 Plex}
.prompt .body .ph{background:#EFE9FF;color:var(--vio);border-radius:1.2mm;padding:0 1mm;font-weight:700}
.prompt.weak{border-color:#B9B3CC;box-shadow:1.6mm 1.6mm 0 #D8D3E6}
.prompt.weak .bar{background:#B9B3CC}
.prompt.weak .bar .lbl em{background:#fff;color:#8B85A1}
.prompt.weak .body{color:#5E587A}
.prompt.strong .bar .lbl em{background:var(--lime)}
.prompt.acc{border-color:var(--acc);box-shadow:1.6mm 1.6mm 0 var(--acc)}
.prompt.acc .bar{background:var(--acc);color:var(--acc-ink)}
.prompt .note{border-top:.3mm dashed #CFC8E3;padding:1.8mm 4mm;font:600 8.4pt/1.6 Plex;color:#6A6487;background:#FAF8FF}
.prompt .note b{color:var(--ink)}
/* chat result mock */
.chat{background:#fff;border-radius:5mm;border:.4mm solid #E3DDF0;overflow:hidden;box-shadow:0 2mm 6mm rgba(40,20,90,.09)}
.chat .top{display:flex;align-items:center;gap:2mm;padding:2mm 3.5mm;background:#F4F1FB;border-bottom:.3mm solid #E3DDF0;font:800 8pt Cairo;color:#55507A}
.chat .top .av{width:6mm;height:6mm;border-radius:50%;background:var(--vio);display:grid;place-items:center}
.chat .top .av svg{width:4.2mm;height:4.2mm}
.chat .top .res{margin-right:auto;font:800 7pt Cairo;background:var(--ink);color:var(--lime);padding:.5mm 2.2mm;border-radius:5mm}
.chat .msgs{padding:3mm;display:flex;flex-direction:column;gap:2.4mm}
.msg{max-width:88%;padding:2.4mm 3.4mm;border-radius:4mm;font:500 9.3pt/1.72 Plex}
.msg.u{align-self:flex-start;background:var(--ink);color:#fff;border-bottom-right-radius:1mm}
.msg.u.short{font-size:8.8pt}
.msg.a{align-self:flex-end;background:#F5F2FC;border-bottom-left-radius:1mm;max-width:96%}
.msg.a h5{font:800 9pt Cairo;margin-bottom:1mm;color:var(--vio)}
.msg.a ol,.msg.a ul{padding-right:4.5mm;margin:.6mm 0}
.msg.a li{margin-bottom:.5mm}
.msg table{border-collapse:collapse;width:100%;font-size:8.4pt;margin-top:1mm;background:#fff;border-radius:2mm;overflow:hidden}
.msg th{background:var(--vio);color:#fff;font:800 7.6pt Cairo;padding:1.1mm 1.4mm}
.msg td{border-bottom:.3mm solid #E8E3F3;padding:1mm 1.4mm;text-align:center}
.msg.bad{background:#F0EFF3;color:#77728D}
/* callouts */
.call{border-radius:5mm;padding:4mm 5mm;position:relative}
.call h4{font:900 11.5pt Cairo;margin-bottom:1.5mm;display:flex;align-items:center;gap:2mm}
.call h4 svg{width:7mm;height:7mm;flex:none}
.call p,.call li{font-size:9.8pt}
.call.ink{background:var(--ink);color:#fff}
.call.ink h4{color:var(--lime)}
.call.lime{background:var(--lime)}
.call.acc{background:var(--acc);color:var(--acc-ink)}
.call.soft{background:var(--sky)}
.call.line{border:.6mm dashed var(--acc);background:#fff}
.call .qmark{position:absolute;left:4mm;top:-3mm;font:900 40pt/1 Cairo;color:var(--lime)}
/* golden rule */
.gold{background:var(--ink);color:#fff;border-radius:6mm;padding:6mm 7mm;position:relative;overflow:hidden}
.gold .t{font:900 9pt Cairo;color:var(--ink);background:var(--lime);display:inline-block;padding:.6mm 3mm;border-radius:5mm;margin-bottom:2.5mm}
.gold p{font:700 13pt/1.75 Cairo;text-align:right;margin:0}
.gold .q{position:absolute;left:5mm;bottom:-10mm;font:900 80pt/1 Cairo;color:var(--vio);opacity:.7}
/* table */
table.t{width:100%;border-collapse:separate;border-spacing:0;border-radius:4mm;overflow:hidden;border:.5mm solid var(--ink);font-size:9.2pt}
table.t th{background:var(--ink);color:#fff;font:800 9.4pt Cairo;padding:2.3mm 2.5mm;text-align:right}
table.t th:first-child{background:var(--acc);color:var(--acc-ink)}
table.t td{padding:2.2mm 2.5mm;line-height:1.6;border-top:.3mm solid var(--line);background:#fff;vertical-align:top}
table.t td:first-child{font:800 9.2pt Cairo;background:#F6F3FD}
/* summary */
.sum{background:var(--acc);color:var(--acc-ink);border-radius:6mm;padding:5mm 6mm;position:relative;overflow:hidden}
.sum h4{font:900 14pt Cairo;margin-bottom:2mm;display:flex;gap:2mm;align-items:center}
.sum ul{list-style:none}
.sum li{font:600 9.8pt/1.7 Plex;padding:1.6mm 7mm 1.6mm 0;position:relative;border-top:.3mm solid rgba(0,0,0,.12)}
.sheet .sum li:before{content:"✓";position:absolute;right:0;top:1.4mm;font:900 10pt Cairo}
/* exercise */
.ex{border:.6mm solid var(--ink);border-radius:6mm;padding:4.5mm 5mm;background:#fff;position:relative}
.ex .tag{position:absolute;top:-3.6mm;right:6mm;background:var(--ink);color:var(--lime);font:900 9pt Cairo;padding:.8mm 3.5mm;border-radius:5mm}
.ex ol{list-style:none;counter-reset:e}
.ex li{counter-increment:e;position:relative;padding-right:9mm;font-size:9.8pt;line-height:1.7;margin-bottom:1.8mm}
.ex li:before{content:counter(e);position:absolute;right:0;top:.2mm;width:6.2mm;height:6.2mm;border-radius:50%;background:var(--acc);color:var(--acc-ink);font:900 8.5pt/6.2mm Cairo;text-align:center}
/* weak/strong compare */
.vs{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.badge{display:inline-flex;align-items:center;gap:1.2mm;font:900 8pt Cairo;padding:.6mm 2.5mm;border-radius:5mm}
.badge.w{background:#E4E1EC;color:#6F6A88}.badge.s{background:var(--lime);color:var(--ink)}
/* step cards */
.steps{display:grid;gap:3mm}
.step{display:flex;gap:3.5mm;align-items:flex-start;background:#fff;border-radius:4mm;padding:3mm 3.5mm;border:.4mm solid var(--line)}
.step .n{flex:none;width:9mm;height:9mm;border-radius:3mm;background:var(--acc);color:var(--acc-ink);display:grid;place-items:center;font:900 12pt Cairo}
.step .ic{flex:none;width:11mm;height:11mm}
.step .ic svg{width:100%;height:100%}
.step h5{font:800 10.3pt Cairo;margin-bottom:.4mm}
.step p{font-size:9.2pt;line-height:1.7;margin:0;text-align:right}
.step .eg{margin-top:1.2mm;font:600 8.6pt/1.6 Plex;background:#F6F3FD;border-radius:2mm;padding:1.2mm 2.4mm;color:#4A4468}
.step .eg:before{content:"مثال: ";font-weight:800;color:var(--vio)}
/* misc */
.pill{display:inline-block;font:800 8pt Cairo;padding:.6mm 3mm;border-radius:5mm;background:var(--ink);color:#fff}
.hr{height:.5mm;background:var(--ink);opacity:.1;margin:3mm 0}
.ico{display:block}
.fillsvg svg{width:100%;height:100%;display:block}
.bignum{font:900 150pt/0.8 Cairo;color:var(--acc)}
"""

def css(bleed=0):
    return CSS.replace("FD", FONT_DIR).replace("BLEED", str(bleed))

# ------------------------------------------------------------------ components (return html)
DOC = []  # doc blocks of the current page (for Word)

def rec(kind, **kw):
    DOC.append(dict(kind=kind, **kw))

def P(text, cls=""):
    rec("p", text=text, cls=cls)
    return '<p class="%s">%s</p>' % (cls, md(text))

def H1(text):
    rec("h1", text=text); return "<h1>%s</h1>" % md(text)

def H2(text, num=None):
    rec("h2", text=(("%s. " % num) if num else "") + text)
    n = '<span class="num">%s</span>' % num if num else ""
    return "<h2>%s%s</h2>" % (n, md(text))

def H3(text):
    rec("h3", text=text); return "<h3>%s</h3>" % md(text)

def KICK(text):
    rec("kick", text=text); return '<div class="kick">%s</div>' % esc(text)

def BUL(items, cls=""):
    rec("bul", items=items)
    return '<ul class="bul %s">%s</ul>' % (cls, "".join("<li>%s</li>" % md(i) for i in items))

def ph(s):
    """highlight [placeholders] in prompts"""
    return re.sub(r"\[([^\]]+)\]", r'<span class="ph">[\1]</span>', s)

def PROMPT(text, kind="strong", label=None, note=None, cls=""):
    lbl = label or {"strong": "أمر احترافي", "weak": "أمر ضعيف", "acc": "قالب جاهز", "neutral": "أمر"}[kind]
    em = {"strong": "بعد ✓", "weak": "قبل", "acc": "انسخ وعدّل", "neutral": "جرّبه"}[kind]
    rec("prompt", text=text, label=lbl, pkind=kind, note=note)
    body = "<br>".join(ph(md(x)) for x in text.split("\n"))
    nt = '<div class="note">%s</div>' % md(note) if note else ""
    dots = '<span class="dots"><i style="background:#FF5A47"></i><i style="background:#FFB21E"></i><i style="background:#C6F432"></i></span>'
    return ('<div class="prompt %s %s"><div class="bar"><span class="lbl">%s <em>%s</em></span>%s</div>'
            '<div class="body">%s</div>%s</div>') % (kind, cls, esc(lbl), em, dots, body, nt)

FIGS = []  # registry of figure ids (for rasterising into Word)

def FIG(inner, h, cap=None, bg=None, id_=None, cls="", pad=0, alt=""):
    fid = id_ or uid("fig")
    FIGS.append(fid)
    rec("fig", id=fid, cap=cap, h=h, alt=alt or cap or "")
    style = "height:%smm;" % h if h else ""
    if bg: style += "background:%s;" % bg
    if pad: style += "padding:%smm;" % pad
    c = '<div class="cap">%s</div>' % esc(cap) if cap else ""
    return '<div class="figwrap"><div class="fig %s" id="%s" style="%s">%s</div>%s</div>' % (cls, fid, style, inner, c)

def BOX(inner, cls, title=None, ic=None, items=None, doc_text=None):
    rec("call", title=title, text=doc_text, items=items, cls=cls)
    h = ""
    if title:
        h = "<h4>%s%s</h4>" % (icon_svg(ic, "currentColor", "transparent") if ic else "", esc(title))
    return '<div class="call %s">%s%s</div>' % (cls, h, inner)

def CALL(title, text=None, items=None, cls="soft", ic=None):
    inner = ""
    if text: inner += "".join("<p>%s</p>" % md(x) for x in text.split("\n"))
    if items: inner += '<ul class="bul">%s</ul>' % "".join("<li>%s</li>" % md(i) for i in items)
    return BOX(inner, cls, title, ic, items, text)

def GOLD(title, text):
    rec("gold", title=title, text=text)
    return '<div class="gold"><span class="t">%s</span><p>%s</p><div class="q">”</div></div>' % (esc(title), md(text))

def TABLE(head, rows):
    rec("table", head=head, rows=rows)
    th = "".join("<th>%s</th>" % esc(h) for h in head)
    tr = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % md(c) for c in r) for r in rows)
    return '<table class="t"><tr>%s</tr>%s</table>' % (th, tr)

def SUM(title, items):
    rec("sum", title=title, items=items)
    return ('<div class="sum"><h4>%s %s</h4><ul>%s</ul></div>' %
            ('<svg width="22" height="22" viewBox="0 0 64 64">%s</svg>' % icon("star", "currentColor"), esc(title),
             "".join("<li>%s</li>" % md(i) for i in items)))

def EX(title, items, intro=None):
    rec("ex", title=title, items=items, intro=intro)
    i = "<p>%s</p>" % md(intro) if intro else ""
    return '<div class="ex"><span class="tag">✎ %s</span>%s<ol>%s</ol></div>' % (esc(title), i, "".join("<li>%s</li>" % md(x) for x in items))

def STEPS(items, cols=1, num=True, ics=None):
    """items: (title, text, example)"""
    rec("steps", items=items)
    out = []
    for k, it in enumerate(items):
        ttl, txt = it[0], it[1]
        eg = it[2] if len(it) > 2 else None
        lead = ('<div class="ic">%s</div>' % icon_svg(ics[k], INK, WHITE, tile=None)) if ics else ('<div class="n">%d</div>' % (k + 1) if num else "")
        out.append('<div class="step">%s<div><h5>%s</h5><p>%s</p>%s</div></div>' % (
            lead, md(ttl), md(txt), '<div class="eg">%s</div>' % md(eg) if eg else ""))
    return '<div class="steps" style="grid-template-columns:repeat(%d,1fr)">%s</div>' % (cols, "".join(out))

def ROW(*cols, ratio=None, gap=6, align="stretch"):
    ratio = ratio or [1] * len(cols)
    return '<div class="row" style="gap:%smm;align-items:%s">%s</div>' % (
        gap, align, "".join('<div class="col" style="flex:%s">%s</div>' % (r, c) for r, c in zip(ratio, cols)))

def RAW(h):
    return h

# chat mock --------------------------------------------------------
BOT_MINI = '<svg viewBox="0 0 64 64"><rect x="8" y="10" width="48" height="42" rx="14" fill="#fff"/><rect x="16" y="20" width="10" height="8" rx="4" fill="#6B2BFF"/><rect x="38" y="20" width="10" height="8" rx="4" fill="#6B2BFF"/><path d="M24,38 q8,7 16,0" stroke="#6B2BFF" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'

def CHAT(user, ai_html, title="المساعد الذكي", res="النتيجة", bad=False, ushort=True):
    u = '<div class="msg u %s">%s</div>' % ("short" if ushort else "", md(user)) if user else ""
    return ('<div class="chat"><div class="top"><span class="av">%s</span>%s<span class="res">%s</span></div>'
            '<div class="msgs">%s<div class="msg a %s">%s</div></div></div>') % (
        BOT_MINI, esc(title), esc(res), u, "bad" if bad else "", ai_html)

def RESULT(user, ai_html, h=None, cap="نتيجة تقريبية لما سيظهر لك", res="النتيجة", bad=False):
    """Chat result as a figure (rasterised into Word)."""
    return FIG(CHAT(user, ai_html, res=res, bad=bad), h, cap, cls="chatfig")

def REC(kind, **kw):
    """record a doc block at this exact position inside a body expression"""
    rec(kind, **kw); return ""
