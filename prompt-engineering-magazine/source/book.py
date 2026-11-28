# -*- coding: utf-8 -*-
import kit
from kit import *
from scenes import *

PAGES = []   # list of dict(html, doc, kind, ch)
ACC_DK = {"#C6F432": "#5E7A00", "#16C5F0": "#0A86A8", "#FFB21E": "#B36A00", "#2EE6A6": "#0C946A"}

def add(ch, inner, kind="content", dark=False, folio=True, rh=True, bg=None, doc_image=False, title=None):
    acc, accink, name = CHAP[ch]
    dk = ACC_DK.get(acc, acc)
    num = len(PAGES) + 1
    style = "--acc:%s;--acc-ink:%s;--acc-dk:%s;" % (acc, accink, dk)
    if bg: style += "background:%s;" % bg
    head = ""
    if rh:
        head = ('<div class="rh"><span class="tag"><i></i>%s</span><span class="brand">PROMPT ENGINEERING · AR</span></div>' % esc(name))
    fol = '<div class="folio"><b>%d</b></div>' % num if folio else ""
    h = '<section class="sheet %s" style="%s">%s<div class="page">%s%s</div></section>' % (
        "dark" if dark else "", style, inner.get("bleed", "") if isinstance(inner, dict) else "", head,
        (inner["body"] if isinstance(inner, dict) else inner))
    h = h.replace("</div></section>", fol + "</div></section>", 1) if folio else h
    PAGES.append(dict(html=h, doc=list(kit.DOC), kind=kind, ch=ch, num=num, doc_image=doc_image, title=title))
    kit.DOC.clear()

def reset():
    kit.DOC.clear()

# =================================================================== AI LOGOS
import os as _os, re as _re
_LOGO_DIR = _os.path.join(_os.path.dirname(__file__), "logos")
def _logo(fn):
    s = open(_os.path.join(_LOGO_DIR, fn)).read()
    s = _re.sub(r'\s(height|width|style)="[^"]*"', "", s, count=3)
    return s.replace("<svg", '<svg width="100%" height="100%"', 1).replace('fill="currentColor"', 'fill="#000000"')

def ai_logos():
    items = [("gemini-color.svg", "Gemini"), ("claude-color.svg", "Claude"), ("openai.svg", "ChatGPT"), ("deepseek-color.svg", "DeepSeek"), (None, "Higgsfield")]
    out = []
    for fn, name in items:
        inner = ('<span style="width:8.6mm;height:8.6mm;display:block">%s</span>' % _logo(fn)) if fn else \
                '<span style="font:800 7pt/1 Mono;color:#120E2A;letter-spacing:-.2px">Higgs<br>field</span>'
        out.append('<div style="display:flex;flex-direction:column;align-items:center;gap:1mm">'
                   '<span style="width:13mm;height:13mm;border-radius:3.4mm;background:#fff;display:grid;place-items:center;text-align:center;box-shadow:0 0 0 .4mm rgba(255,255,255,.25)">%s</span>'
                   '<span style="font:700 7.2pt/1 Plex;color:#E7E2FF">%s</span></div>' % (inner, name))
    return "".join(out)

# =================================================================== COVER
def cover():
    reset()
    bleed = ('<div class="full" style="background:radial-gradient(120mm 120mm at 70%% 62%%,#3A1F8F 0%%,#120E2A 70%%)"></div>'
             '<svg class="full" viewBox="0 0 216 303" preserveAspectRatio="none" style="width:100%%;height:100%%;opacity:.09">%s</svg>') % (
        "".join('<line x1="%d" y1="0" x2="%d" y2="303" stroke="#fff" stroke-width=".25"/>' % (x, x) for x in range(0, 217, 12)) +
        "".join('<line x1="0" y1="%d" x2="216" y2="%d" stroke="#fff" stroke-width=".25"/>' % (y, y) for y in range(0, 304, 12)))
    body = """
<div style="position:absolute;inset:0;padding:16mm 15mm 13mm;display:flex;flex-direction:column;color:#fff">
  <div style="display:flex;justify-content:flex-start">
    <span style="font:800 9.5pt/1 Cairo;background:#C6F432;color:#120E2A;padding:2mm 4.5mm;border-radius:6mm">دليل تعليمي عام لكل المهتمين والمستخدمين والطلاب</span>
  </div>
  <div style="position:relative;margin-top:10mm">
    <div style="font:900 92pt/1.12 Cairo;letter-spacing:0">هندسة</div>
    <div style="font:900 92pt/1.12 Cairo;letter-spacing:0;color:#C6F432;margin-top:-2mm">الأوامر</div>
    <div style="position:absolute;top:2mm;left:0;width:44mm;height:44mm;border-radius:50%%;background:#FF3D9A;transform:rotate(-10deg);box-shadow:0 0 0 2mm #120E2A,0 0 0 2.8mm #FF3D9A;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.2mm;text-align:center;color:#fff">
      <div style="font:900 17pt/1.15 Cairo">دخل إضافي</div>
      <div style="width:16mm;height:.6mm;background:#fff;opacity:.7;border-radius:1mm"></div>
      <div style="font:800 10pt/1.35 Cairo">وحتى تكسب<br>المال!</div>
    </div>
  </div>
  <div style="margin-top:7mm;display:flex">
    <span style="font:700 16pt/1 Mono;direction:ltr;unicode-bidi:isolate;color:#fff;border:.6mm solid #fff;border-radius:3mm;padding:2mm 4mm">(Prompt Engineering)</span>
  </div>
  <div style="font:800 15.5pt/1.55 Cairo;margin-top:6mm;max-width:150mm;color:#fff;text-wrap:balance">الدليل العملي لهندسة الأوامر في الذكاء الاصطناعي للمبتدئين</div>
  <div style="font:500 11.5pt/1.7 Plex;margin-top:2mm;max-width:135mm;color:#CFC7F5;text-wrap:balance">من الصفر إلى الاستخدام الواعي والعملي في الدراسة والعمل والحياة اليومية</div>
  <div style="flex:1;position:relative;margin:3mm -8mm 4mm;min-height:0">
    <div class="fillsvg" style="position:absolute;inset:0">%s</div>
    <div style="position:absolute;bottom:4mm;right:10mm;background:#fff;color:#120E2A;border-radius:4mm;padding:2.5mm 4.5mm;font:900 11.5pt/1.2 Cairo;transform:rotate(3deg);box-shadow:1.5mm 1.5mm 0 #C6F432">35 قالباً جاهزاً للنسخ</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;border-top:.5mm solid rgba(255,255,255,.25);padding-top:4mm">
    <div><div style="font:700 9pt/1.4 Cairo;color:#B9AEF0">تأليف</div><div style="font:900 18pt/1.3 Cairo">الأستاذ حمزة علي</div></div>
    <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1.6mm">
      <div style="font:700 8pt/1.2 Cairo;color:#B9AEF0">للاستخدام مع أشهر أدوات الذكاء الاصطناعي</div>
      <div style="display:flex;gap:2.6mm;direction:ltr">%s</div>
    </div>
  </div>
</div>""" % (cover_art(), ai_logos())
    rec("cover")
    add(0, {"bleed": bleed, "body": body}, kind="cover", dark=True, folio=False, rh=False, doc_image=True, title="الغلاف الأمامي")

# =================================================================== BOOK CARD
def card_page():
    reset()
    body = (
        KICK("بطاقة الكتاب") + H1("بطاقة الكتاب والهدف التعليمي العام") +
        FIG(svg(800, 300, "".join([
            '<rect width="800" height="300" rx="30" fill="%s"/>' % VIO,
            grid_bg_s(800, 300),
            person(80, 40, .95, CORAL, SKIN, HAIR, "short", "stand"),
            person(190, 50, .9, CYAN, SKIN2, HAIR, "hijab", "phone"),
            person(290, 40, .95, AMBER, SKIN, "#5A3A22", "bun", "stand"),
            person(400, 70, .8, MINT, SKIN2, HAIR, "short", "wave"),
            bot(560, 70, 1.15, LIME, INK, VIO, "happy"),
            sparkle(520, 50, 18, LIME), sparkle(740, 250, 14, WHITE)])), 62, "لكل الأعمار والخلفيات: طلاب، موظفون، أولياء أمور، وأصحاب مشاريع", alt="أشخاص متنوعون مع مساعد ذكي") +
        '<div class="mt4"></div>' +
        ROW(CALL("الفئة المستهدفة", "عامة الناس من مختلف الأعمار والخلفيات (طلاب، موظفون، أولياء أمور، أصحاب مشاريع، وكل شخص يرغب في الاستفادة من الذكاء الاصطناعي في حياته اليومية) **دون اشتراط أي خبرة تقنية أو برمجية**.", cls="soft", ic="people"),
            CALL("الهدف التعليمي العام", "تمكين كل شخص — بغض النظر عن عمره أو تخصصه أو خلفيته التقنية — من استخدام الذكاء الاصطناعي بوعي ووضوح في حياته اليومية، عبر تحويله من أداة غامضة أو مجرد محرك بحث تقليدي إلى **مساعد شخصي ذكي** يوفّر الوقت ويساعد على التعلم والتخطيط والإبداع، مع ترسيخ مهارات التحقق من المعلومات وحماية الخصوصية.", cls="lime", ic="target"), gap=5) +
        '<div class="grow"></div>' +
        GOLD("القاعدة الذهبية للكتاب", "الذكاء الاصطناعي يشبه مساعداً شديد الذكاء وسريع التنفيذ، لكنه ==لا يقرأ أفكارك==؛ كلما كان طلبك أوضح وأكثر تحديداً، كانت نتيجته أقرب لما تتخيله."))
    add(0, body)

def grid_bg_s(w, h):
    return grid_bg(w, h, 40, "#fff", .12)

# =================================================================== TOC
TOC = [
    (0, "مقدمة الكتاب", "لماذا هندسة الأوامر؟ لمن هذا الكتاب؟ والمخرجات التعليمية الأساسية", "rocket"),
    (1, "مدخل إلى عالم الأوامر والذكاء الاصطناعي", "المفاهيم، المقارنات، المعجم", "chat"),
    (2, "تشريح الأمر الناجح", "الصيغة الذهبية والعناصر الستة", "layout"),
    (3, "تقنيات عملية لرفع دقة النتائج", "الأمثلة، التفكير المتدرج، التقسيم، والحوار", "brain"),
    (4, "أوامر الدراسة والعمل والإنتاجية اليومية", "التلخيص، التعلم، الكتابة، والوقت", "cal"),
    (5, "مدخل مبسط لأوامر توليد الصور", "العناصر الخمسة وأمثلة قبل وبعد", "image"),
    (6, "الأخطاء الشائعة وفن التحسين بالتكرار", "تفادي الهلوسة وحماية الخصوصية", "warn"),
    (7, "مكتبة الأوامر الجاهزة", "35 قالباً وقائمة الفحص وخريطة الطريق", "book"),
    (8, "خاتمة الكتاب", "بداية رحلتك العملية مع الذكاء الاصطناعي", "flag"),
]
TOC_PAGES = {}

def toc_page():
    reset()
    rows = []
    for ch, title, sub, ic in TOC:
        acc = CHAP[ch][0]; ink = CHAP[ch][1]
        lab = "00" if ch == 0 else ("✦" if ch == 8 else "%02d" % ch)
        lbl = CHAP[ch][2]
        rows.append(
            '<div style="display:flex;align-items:center;gap:4mm;padding:2.6mm 0;border-bottom:.35mm solid #E3DDF0">'
            '<div style="flex:none;width:17mm;height:17mm;border-radius:5mm;background:%s;color:%s;display:grid;place-items:center;font:900 18pt Cairo">%s</div>'
            '<div style="flex:1"><div style="font:800 8pt Cairo;color:#8A84A3">%s</div><div style="font:900 13.5pt/1.3 Cairo">%s</div><div style="font:500 8.8pt Plex;color:#5E587A">%s</div></div>'
            '<div style="flex:none;width:10mm;height:10mm">%s</div>'
            '<div style="flex:none;font:900 15pt Cairo;width:12mm;text-align:left">{P%d}</div></div>' % (acc, ink, lab, lbl, title, sub, icon_svg(ic, "#C9C2DE"), ch))
    rec("toc", items=[(CHAP[c][2], t_, s) for c, t_, s, i in TOC])
    body = ('<div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:5mm">'
            '<div><div class="kick">الفهرس</div><h1 style="font-size:40pt;margin:0">فهرس<br>المحتويات</h1></div>'
            '<div style="width:62mm;height:42mm">%s</div></div>' % svg(400, 270, bot(150, 60, 1.1, VIO, INK, LIME, "happy") + sparkle(60, 60, 20, LIME) + sparkle(350, 200, 16, PINK) + bubble(250, 10, 140, 70, LIME, "left") + lines(268, 30, 104, 2, 18, INK, 7)) +
            "".join(rows))
    add(0, body, kind="toc", doc_image=False)

# =================================================================== OPENERS
OPEN_TITLES = {
    0: ("تمهيد", "مقدمة الكتاب", "لماذا يحصل شخص على إجابات مذهلة، بينما يحصل آخر على إجابات عامة ومكررة رغم أنهما يستخدمان الأداة نفسها؟"),
    1: ("الفصل الأول", "مدخل إلى عالم الأوامر والذكاء الاصطناعي", "ما هو الأمر؟ كيف يفهمك الذكاء الاصطناعي؟ وما الفرق بينه وبين محرك البحث؟"),
    2: ("الفصل الثاني", "تشريح الأمر الناجح (الصيغة الذهبية)", "ستة عناصر بسيطة تحوّل أي طلب عادي إلى أمر احترافي يفهمك من المرة الأولى."),
    3: ("الفصل الثالث", "تقنيات عملية لرفع دقة النتائج", "الأمثلة، التفكير خطوة بخطوة، تقسيم المهام، وتقنية «اسألني قبل أن تجيب»."),
    4: ("الفصل الرابع", "أوامر الدراسة والعمل والإنتاجية اليومية", "قوالب جاهزة للتلخيص والتعلّم والكتابة المهنية وتنظيم الوقت."),
    5: ("الفصل الخامس", "مدخل مبسط لأوامر توليد الصور", "حوّل فكرة في خيالك إلى صورة جاهزة خلال ثوانٍ — دون فرشاة أو برامج معقدة."),
    6: ("الفصل السادس", "الأخطاء الشائعة وفن التحسين بالتكرار", "تعامل مع الذكاء الاصطناعي بعقلية الشريك الذكي لا بعقلية المتلقي السلبي."),
    7: ("الفصل السابع", "مكتبة الأوامر الجاهزة وخريطة الطريق", "35 قالباً جاهزاً للنسخ والتعديل، وقائمة فحص، وخريطة لمواصلة الرحلة."),
}

def opener(ch):
    reset()
    acc, ink, _ = CHAP[ch]
    lab, title, sub = OPEN_TITLES[ch]
    numtxt = "00" if ch == 0 else "%02d" % ch
    TOC_PAGES[ch] = len(PAGES) + 1
    bleed = '<div class="full" style="background:%s"></div><div class="full" style="background:radial-gradient(110mm 110mm at 30%% 40%%,%s55,transparent 70%%)"></div>' % (INK, acc)
    body = '''
<div style="position:absolute;inset:0;padding:18mm 16mm 16mm;display:flex;flex-direction:column;color:#fff">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
    <span style="font:900 11pt Cairo;background:%s;color:%s;padding:1.2mm 4.5mm;border-radius:6mm">%s</span>
    <span style="font:900 120pt/0.78 Cairo;color:%s;letter-spacing:-4px;direction:ltr">%s</span>
  </div>
  <div class="fillsvg" style="flex:1;margin:4mm -6mm 0;min-height:0">%s</div>
  <div style="font:900 34pt/1.2 Cairo;letter-spacing:-.5px;max-width:170mm">%s</div>
  <div style="font:500 13pt/1.7 Plex;color:#D9D3F2;margin-top:3mm;max-width:160mm">%s</div>
  <div style="height:2mm;width:40mm;background:%s;border-radius:2mm;margin-top:6mm"></div>
</div>''' % (acc, ink, lab, acc, numtxt, opener_art(ch), title, sub, acc)
    rec("opener", label=lab, title=title, sub=sub)
    add(ch, {"bleed": bleed, "body": body}, kind="opener", dark=True, folio=False, rh=False, doc_image=True, title=lab + " — " + title)
