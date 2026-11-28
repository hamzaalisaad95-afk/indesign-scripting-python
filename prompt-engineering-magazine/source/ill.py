# -*- coding: utf-8 -*-
"""Vector illustration library for the magazine (bold, modern, flat + gradients)."""
import itertools, math, random, re

INK = "#120E2A"; PAPER = "#FBF8F2"; VIO = "#6B2BFF"; LIME = "#C6F432"; CORAL = "#FF5A47"
CYAN = "#16C5F0"; AMBER = "#FFB21E"; PINK = "#FF3D9A"; MINT = "#2EE6A6"; SKY = "#ECE7FF"
WHITE = "#FFFFFF"; SKIN = "#F2B48C"; SKIN2 = "#C98A5E"; HAIR = "#2A1B14"

_c = itertools.count(1)
def uid(p="g"):
    return "%s%d" % (p, next(_c))

def svg(w, h, body, defs="", cls="ill", style=""):
    return ('<svg class="%s" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" '
            'preserveAspectRatio="xMidYMid meet" style="%s"><defs>%s</defs>%s</svg>' % (cls, w, h, style, defs, body))

def lin(id_, c1, c2, x2=1, y2=1):
    return '<linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (id_, x2, y2, c1, c2)

def rad(id_, c1, c2):
    return '<radialGradient id="%s" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>' % (id_, c1, c2)

_AR = re.compile(r"[\u0600-\u06FF]")
def t(x, y, s, txt, fill=INK, w=800, anchor="middle", fam="Cairo", extra=""):
    if _AR.search(txt):  # Arabic: render RTL so punctuation/numbers sit on the correct side
        anchor = {"end": "start", "start": "end"}.get(anchor, anchor)
        extra += ' direction="rtl" unicode-bidi="embed"'
    return '<text x="%s" y="%s" font-family="%s" font-weight="%s" font-size="%s" fill="%s" text-anchor="%s" %s>%s</text>' % (x, y, fam, w, s, fill, anchor, extra, txt)

def sparkle(x, y, s, c=LIME):
    p = "M{0},{1} Q{0},{3} {4},{3} Q{0},{3} {0},{5} Q{0},{3} {6},{3} Q{0},{3} {0},{1}Z".format(
        x, y - s, 0, y, x + s, y + s, x - s)
    return '<path d="%s" fill="%s"/>' % (p, c)

def dots(x, y, cols, rows, gap, r, c, op=.5):
    return "".join('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (x + i * gap, y + j * gap, r, c, op)
                   for i in range(cols) for j in range(rows))

# ------------------------------------------------------------------ characters
def bot(x, y, s=1, body=VIO, screen=INK, eye=LIME, mood="happy", arms=True):
    """AI mascot; (x,y) = top-left of head, head 120*s wide."""
    g = uid("b")
    k = s
    eyes = {
        "happy": '<path d="M{a},{b} q10,-12 20,0" stroke="{e}" stroke-width="{w}" fill="none" stroke-linecap="round"/><path d="M{c},{b} q10,-12 20,0" stroke="{e}" stroke-width="{w}" fill="none" stroke-linecap="round"/>',
        "think": '<rect x="{a}" y="{b2}" width="18" height="18" rx="9" fill="{e}"/><rect x="{c}" y="{b2}" width="18" height="10" rx="5" fill="{e}"/>',
        "wow": '<circle cx="{a1}" cy="{b}" r="10" fill="{e}"/><circle cx="{c1}" cy="{b}" r="10" fill="{e}"/>',
        "confused": '<path d="M{a},{b2} l18,10 M{a},{b3} l18,-10" stroke="{e}" stroke-width="{w}" stroke-linecap="round"/><circle cx="{c1}" cy="{b}" r="9" fill="{e}"/>',
        "sly": '<rect x="{a}" y="{b}" width="20" height="6" rx="3" fill="{e}"/><rect x="{c}" y="{b}" width="20" height="6" rx="3" fill="{e}"/>',
    }[mood].format(a=28, c=72, a1=38, c1=82, b=58, b2=50, b3=60, e=eye, w=7)
    mouth = '<path d="M48,78 q12,10 24,0" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>' % eye
    if mood == "wow":
        mouth = '<ellipse cx="60" cy="80" rx="8" ry="7" fill="%s"/>' % eye
    if mood == "confused":
        mouth = '<path d="M46,82 q7,-6 14,0 t14,0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>' % eye
    arm = ""
    if arms:
        arm = ('<path d="M6,150 q-26,10 -30,40" stroke="%s" stroke-width="16" stroke-linecap="round" fill="none"/>'
               '<path d="M114,150 q26,-6 34,-36" stroke="%s" stroke-width="16" stroke-linecap="round" fill="none"/>'
               '<circle cx="148" cy="112" r="11" fill="%s"/><circle cx="-24" cy="192" r="11" fill="%s"/>') % (body, body, body, body)
    return ('<g transform="translate(%s,%s) scale(%s)">'
            '<line x1="60" y1="-4" x2="60" y2="-26" stroke="%s" stroke-width="6"/>'
            '<circle cx="60" cy="-30" r="10" fill="%s"/>'
            '%s'
            '<rect x="10" y="118" width="100" height="78" rx="28" fill="%s"/>'
            '<rect x="34" y="136" width="52" height="30" rx="10" fill="%s" opacity=".25"/>'
            '<rect x="-8" y="30" width="16" height="40" rx="8" fill="%s"/><rect x="112" y="30" width="16" height="40" rx="8" fill="%s"/>'
            '<rect x="0" y="0" width="120" height="108" rx="34" fill="%s"/>'
            '<rect x="12" y="14" width="96" height="80" rx="24" fill="%s"/>'
            '%s%s</g>') % (x, y, k, body, LIME if body != LIME else VIO, arm, body, WHITE, body, body,
                           body, screen, eyes, mouth)

def person(x, y, s=1, shirt=CORAL, skin=SKIN, hair=HAIR, style="short", pose="stand"):
    """Flat person; (x,y) top of head; ~90 wide, ~250 tall at s=1."""
    hairs = {
        "short": '<path d="M18,30 q0,-32 32,-32 q32,0 32,32 q-6,-14 -32,-14 q-26,0 -32,14z" fill="%s"/>' % hair,
        "long": '<path d="M14,40 q0,-42 36,-42 q36,0 36,42 l4,50 q-12,6 -16,-8 l-2,-40 q-22,-8 -44,0 l-2,40 q-4,14 -16,8z" fill="%s"/>' % hair,
        "hijab": '<path d="M8,44 q0,-48 42,-48 q42,0 42,48 l4,60 q-46,22 -92,0z" fill="%s"/>' % hair,
        "bun": '<circle cx="50" cy="-6" r="13" fill="%s"/><path d="M18,30 q0,-32 32,-32 q32,0 32,32 q-6,-16 -32,-16 q-26,0 -32,16z" fill="%s"/>' % (hair, hair),
    }[style]
    face = '<circle cx="50" cy="36" r="30" fill="%s"/>' % skin
    if style == "hijab":
        face = '<path d="M8,44 q0,-48 42,-48 q42,0 42,48 l4,60 q-46,22 -92,0z" fill="%s"/><ellipse cx="50" cy="40" rx="25" ry="28" fill="%s"/>' % (hair, skin)
        hairs = ""
    feats = ('<circle cx="40" cy="38" r="3.4" fill="%s"/><circle cx="60" cy="38" r="3.4" fill="%s"/>'
             '<path d="M42,52 q8,6 16,0" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>') % (INK, INK, INK)
    arms = ('<path d="M10,100 q-14,40 -6,78" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>'
            '<path d="M90,100 q14,40 6,78" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>') % (shirt, shirt)
    if pose == "wave":
        arms = ('<path d="M10,100 q-14,40 -6,78" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>'
                '<path d="M90,100 q22,-16 24,-56" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>'
                '<circle cx="114" cy="40" r="10" fill="%s"/>') % (shirt, shirt, skin)
    if pose == "phone":
        arms = ('<path d="M10,100 q-14,40 -6,78" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>'
                '<path d="M90,100 q18,24 -8,40" stroke="%s" stroke-width="18" stroke-linecap="round" fill="none"/>'
                '<rect x="60" y="112" width="26" height="42" rx="6" fill="%s"/><rect x="63" y="116" width="20" height="32" rx="3" fill="%s"/>') % (shirt, shirt, INK, CYAN)
    return ('<g transform="translate(%s,%s) scale(%s)">'
            '<rect x="30" y="170" width="16" height="78" rx="8" fill="%s"/><rect x="54" y="170" width="16" height="78" rx="8" fill="%s"/>'
            '%s<path d="M6,110 q0,-30 44,-30 q44,0 44,30 l0,72 q-44,10 -88,0z" fill="%s"/>'
            '<rect x="42" y="62" width="16" height="22" fill="%s"/>%s%s%s</g>') % (
        x, y, s, INK, INK, arms, shirt, skin, face, hairs, feats)

# ------------------------------------------------------------------ UI pieces
def window(x, y, w, h, fill=WHITE, bar=INK, r=18, title=""):
    return ('<g><rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="4"/>'
            '<path d="M%s,%s h%s v26 h-%s z" fill="%s"/>'
            '<rect x="%s" y="%s" width="%s" height="30" rx="%s" fill="%s"/>'
            '<circle cx="%s" cy="%s" r="5" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/>%s</g>') % (
        x, y, w, h, r, fill, bar, x, y + 12, w, w, bar, x, y, w, r, bar,
        x + w - 22, y + 15, CORAL, x + w - 40, y + 15, AMBER, x + w - 58, y + 15, LIME,
        t(x + 20, y + 21, 13, title, WHITE, 700, "start") if title else "")

def lines(x, y, w, n, gap=14, c="#D9D3EA", hgt=6, last=.6):
    out = []
    for i in range(n):
        ww = w * (last if i == n - 1 else (0.75 + 0.25 * ((i * 37) % 10) / 10))
        out.append('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/>' % (x + w - ww, y + i * gap, ww, hgt, hgt / 2, c))
    return "".join(out)

def bubble(x, y, w, h, fill, tail="right", r=22):
    tl = ('<path d="M%s,%s l18,14 l-30,0z" fill="%s"/>' % (x + w - 30, y + h - 2, fill) if tail == "right"
          else '<path d="M%s,%s l-18,14 l30,0z" fill="%s"/>' % (x + 30, y + h - 2, fill))
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/>%s' % (x, y, w, h, r, fill, tl)

def icon(name, c=INK, bg=None, size=64):
    """Simple bold icons in 64x64 box."""
    p = {
        "mask": '<path d="M8,18 q24,-10 48,0 q2,26 -24,34 q-26,-8 -24,-34z" fill="{c}"/><ellipse cx="22" cy="28" rx="6" ry="4" fill="{b}"/><ellipse cx="42" cy="28" rx="6" ry="4" fill="{b}"/>',
        "map": '<path d="M6,14 l16,-6 l20,8 l16,-6 v42 l-16,6 l-20,-8 l-16,6z" fill="{c}"/><path d="M22,8 v42 M42,16 v42" stroke="{b}" stroke-width="3"/>',
        "target": '<circle cx="32" cy="32" r="26" fill="{c}"/><circle cx="32" cy="32" r="17" fill="{b}"/><circle cx="32" cy="32" r="8" fill="{c}"/>',
        "fence": '<rect x="6" y="40" width="52" height="7" fill="{c}"/><rect x="6" y="24" width="52" height="7" fill="{c}"/><path d="M10,56 v-40 l5,-8 l5,8 v40z M29,56 v-40 l5,-8 l5,8 v40z M48,56 v-40 l5,-8 l5,8 v40z" fill="{c}"/>',
        "mega": '<path d="M8,24 h12 l26,-14 v44 l-26,-14 h-12z" fill="{c}"/><rect x="14" y="40" width="9" height="16" rx="3" fill="{c}"/><path d="M52,22 q6,10 0,20" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round"/>',
        "layout": '<rect x="6" y="8" width="52" height="48" rx="6" fill="{c}"/><rect x="12" y="14" width="40" height="8" rx="2" fill="{b}"/><rect x="12" y="26" width="18" height="24" rx="2" fill="{b}"/><rect x="34" y="26" width="18" height="10" rx="2" fill="{b}"/><rect x="34" y="40" width="18" height="10" rx="2" fill="{b}"/>',
        "q": '<circle cx="32" cy="32" r="26" fill="{c}"/>' + '<text x="32" y="45" font-family="Cairo" font-weight="900" font-size="38" fill="{b}" text-anchor="middle">?</text>',
        "doc": '<path d="M12,6 h28 l14,14 v38 h-42z" fill="{c}"/><path d="M40,6 v14 h14" fill="{b}" opacity=".5"/><rect x="18" y="28" width="28" height="4" fill="{b}"/><rect x="18" y="36" width="28" height="4" fill="{b}"/><rect x="18" y="44" width="18" height="4" fill="{b}"/>',
        "image": '<rect x="6" y="10" width="52" height="44" rx="6" fill="{c}"/><circle cx="20" cy="24" r="6" fill="{b}"/><path d="M10,50 l16,-16 l10,10 l8,-8 l12,14z" fill="{b}"/>',
        "list": '<rect x="6" y="8" width="52" height="48" rx="6" fill="{c}"/><circle cx="16" cy="20" r="3.5" fill="{b}"/><circle cx="16" cy="32" r="3.5" fill="{b}"/><circle cx="16" cy="44" r="3.5" fill="{b}"/><rect x="24" y="18" width="26" height="4" fill="{b}"/><rect x="24" y="30" width="26" height="4" fill="{b}"/><rect x="24" y="42" width="20" height="4" fill="{b}"/>',
        "shield": '<path d="M32,4 l24,10 v18 q0,20 -24,28 q-24,-8 -24,-28 v-18z" fill="{c}"/><path d="M20,32 l9,9 l16,-18" stroke="{b}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "pen": '<path d="M44,6 l14,14 l-34,34 l-18,4 l4,-18z" fill="{c}"/><path d="M40,10 l14,14" stroke="{b}" stroke-width="3"/>',
        "cal": '<rect x="6" y="12" width="52" height="46" rx="6" fill="{c}"/><rect x="6" y="12" width="52" height="12" rx="6" fill="{c}"/><rect x="16" y="6" width="6" height="12" rx="3" fill="{c}"/><rect x="42" y="6" width="6" height="12" rx="3" fill="{c}"/>' + "".join('<rect x="%d" y="%d" width="8" height="7" rx="2" fill="{b}"/>' % (12 + i * 11, 30 + j * 10) for i in range(4) for j in range(2)),
        "rocket": '<path d="M32,4 q16,14 12,38 h-24 q-4,-24 12,-38z" fill="{c}"/><circle cx="32" cy="24" r="6" fill="{b}"/><path d="M20,36 l-10,12 l12,-2z M44,36 l10,12 l-12,-2z" fill="{c}"/><path d="M26,46 q6,14 12,0" fill="' + CORAL + '"/>',
        "brain": '<path d="M32,10 q-8,-6 -16,0 q-10,4 -8,14 q-8,8 0,18 q2,12 14,12 q6,6 10,0z M32,10 q8,-6 16,0 q10,4 8,14 q8,8 0,18 q-2,12 -14,12 q-6,6 -10,0z" fill="{c}"/><path d="M32,10 v44" stroke="{b}" stroke-width="3"/>',
        "chain": '<rect x="4" y="22" width="30" height="20" rx="10" fill="none" stroke="{c}" stroke-width="7"/><rect x="30" y="22" width="30" height="20" rx="10" fill="none" stroke="{c}" stroke-width="7"/>',
        "chat": '<path d="M8,10 h48 v32 h-30 l-12,12 v-12 h-6z" fill="{c}"/><circle cx="22" cy="26" r="3.5" fill="{b}"/><circle cx="32" cy="26" r="3.5" fill="{b}"/><circle cx="42" cy="26" r="3.5" fill="{b}"/>',
        "clock": '<circle cx="32" cy="32" r="26" fill="{c}"/><path d="M32,16 v16 l11,7" stroke="{b}" stroke-width="5" fill="none" stroke-linecap="round"/>',
        "mail": '<rect x="6" y="14" width="52" height="38" rx="6" fill="{c}"/><path d="M8,18 l24,18 l24,-18" stroke="{b}" stroke-width="4" fill="none"/>',
        "book": '<path d="M6,12 q14,-6 26,4 q12,-10 26,-4 v42 q-14,-6 -26,4 q-12,-10 -26,-4z" fill="{c}"/><path d="M32,16 v42" stroke="{b}" stroke-width="3"/>',
        "lock": '<rect x="10" y="28" width="44" height="30" rx="7" fill="{c}"/><path d="M20,28 v-8 q0,-14 12,-14 q12,0 12,14 v8" stroke="{c}" stroke-width="7" fill="none"/><circle cx="32" cy="42" r="5" fill="{b}"/>',
        "warn": '<path d="M32,6 l28,50 h-56z" fill="{c}"/><rect x="29" y="22" width="6" height="18" rx="3" fill="{b}"/><circle cx="32" cy="47" r="3.5" fill="{b}"/>',
        "search": '<circle cx="26" cy="26" r="18" fill="none" stroke="{c}" stroke-width="8"/><path d="M40,40 l16,16" stroke="{c}" stroke-width="9" stroke-linecap="round"/>',
        "loop": '<path d="M14,32 a18,18 0 1 1 6,13" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M8,40 l12,8 l4,-14z" fill="{c}"/>',
        "card": '<rect x="6" y="14" width="52" height="36" rx="6" fill="{c}"/><rect x="6" y="22" width="52" height="7" fill="{b}"/><rect x="12" y="38" width="16" height="5" rx="2" fill="{b}"/>',
        "key": '<circle cx="20" cy="32" r="13" fill="none" stroke="{c}" stroke-width="7"/><path d="M33,32 h24 v9 M48,32 v7" stroke="{c}" stroke-width="7" fill="none"/>',
        "id": '<rect x="4" y="12" width="56" height="40" rx="6" fill="{c}"/><circle cx="20" cy="28" r="6" fill="{b}"/><path d="M10,44 q10,-12 20,0" fill="{b}"/><rect x="36" y="24" width="18" height="4" fill="{b}"/><rect x="36" y="34" width="14" height="4" fill="{b}"/>',
        "heart": '<path d="M32,56 q-26,-16 -26,-32 q0,-14 13,-14 q9,0 13,9 q4,-9 13,-9 q13,0 13,14 q0,16 -26,32z" fill="{c}"/><path d="M14,30 h10 l4,-6 l6,12 l4,-6 h12" stroke="{b}" stroke-width="3" fill="none"/>',
        "brief": '<rect x="6" y="18" width="52" height="38" rx="6" fill="{c}"/><path d="M22,18 v-6 h20 v6" stroke="{c}" stroke-width="5" fill="none"/><rect x="6" y="32" width="52" height="5" fill="{b}"/>',
        "bulb": '<path d="M32,6 q20,0 20,20 q0,10 -9,17 v7 h-22 v-7 q-9,-7 -9,-17 q0,-20 20,-20z" fill="{c}"/><rect x="22" y="52" width="20" height="6" rx="3" fill="{c}"/>',
        "home": '<path d="M6,30 l26,-22 l26,22 v26 h-52z" fill="{c}"/><rect x="26" y="38" width="12" height="18" fill="{b}"/>',
        "chart": '<rect x="8" y="34" width="10" height="22" rx="2" fill="{c}"/><rect x="24" y="22" width="10" height="34" rx="2" fill="{c}"/><rect x="40" y="10" width="10" height="46" rx="2" fill="{c}"/>',
        "check": '<rect x="6" y="6" width="52" height="52" rx="12" fill="{c}"/><path d="M18,32 l9,10 l19,-20" stroke="{b}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "flag": '<rect x="10" y="6" width="6" height="52" rx="3" fill="{c}"/><path d="M16,8 h34 l-8,12 l8,12 h-34z" fill="{c}"/>',
        "phone": '<rect x="16" y="4" width="32" height="56" rx="7" fill="{c}"/><rect x="20" y="10" width="24" height="40" rx="3" fill="{b}"/>',
        "star": '<path d="M32,4 l8,18 l20,2 l-15,13 l5,20 l-18,-10 l-18,10 l5,-20 l-15,-13 l20,-2z" fill="{c}"/>',
        "gift": '<rect x="8" y="24" width="48" height="32" rx="4" fill="{c}"/><rect x="5" y="16" width="54" height="10" rx="3" fill="{c}"/><rect x="29" y="16" width="6" height="40" fill="{b}"/><path d="M32,16 q-14,-14 -16,-4 q0,6 16,4 q16,2 16,-4 q-2,-10 -16,4z" fill="{c}"/>',
        "food": '<ellipse cx="32" cy="40" rx="26" ry="10" fill="{c}"/><path d="M8,38 q24,-30 48,0" fill="{c}" opacity=".7"/><rect x="30" y="8" width="4" height="10" rx="2" fill="{c}"/>',
        "plane": '<path d="M4,34 l56,-24 l-14,44 l-12,-14 l-10,12 v-18z" fill="{c}"/>',
        "moon": '<path d="M40,8 a26,26 0 1 0 16,40 a20,20 0 1 1 -16,-40z" fill="{c}"/>',
        "cup": '<path d="M10,22 h36 v14 q0,16 -18,16 q-18,0 -18,-16z" fill="{c}"/><path d="M46,26 q12,0 10,10 q-2,8 -12,6" stroke="{c}" stroke-width="5" fill="none"/>',
        "people": '<circle cx="22" cy="20" r="9" fill="{c}"/><circle cx="44" cy="20" r="9" fill="{c}"/><path d="M6,54 q0,-22 16,-22 q16,0 16,22z M28,54 q0,-22 16,-22 q16,0 16,22z" fill="{c}"/>',
        "box": '<path d="M32,6 l26,12 v28 l-26,12 l-26,-12 v-28z" fill="{c}"/><path d="M6,18 l26,12 l26,-12 M32,30 v28" stroke="{b}" stroke-width="3" fill="none"/>',
        "wand": '<path d="M8,56 l34,-34" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M48,6 l3,8 l8,3 l-8,3 l-3,8 l-3,-8 l-8,-3 l8,-3z" fill="{c}"/>',
        "eye": '<path d="M4,32 q28,-30 56,0 q-28,30 -56,0z" fill="{c}"/><circle cx="32" cy="32" r="10" fill="{b}"/><circle cx="32" cy="32" r="4" fill="{c}"/>',
    }[name].replace("{c}", c).replace("{b}", bg or WHITE)
    return p

def icon_svg(name, c=INK, bg=WHITE, size=None, tile=None):
    body = icon(name, c, bg)
    if tile:
        body = '<rect x="-12" y="-12" width="88" height="88" rx="24" fill="%s"/>' % tile + body
        return ('<svg class="ico" xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 88 88">%s</svg>' % body)
    return '<svg class="ico" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">%s</svg>' % body
