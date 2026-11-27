# -*- coding: utf-8 -*-
from ill import *

def blob(cx, cy, r, c, op=1, seed=1):
    rnd = random.Random(seed)
    pts = []
    n = 8
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (0.82 + 0.3 * rnd.random())
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = "M%.1f,%.1f " % ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    for i in range(n):
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        d += "Q%.1f,%.1f %.1f,%.1f " % (p1[0], p1[1], (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)
    return '<path d="%sZ" fill="%s" opacity="%s"/>' % (d, c, op)

def grid_bg(w, h, step=40, c="#FFFFFF", op=.07):
    s = "".join('<line x1="%d" y1="0" x2="%d" y2="%d" stroke="%s" stroke-opacity="%s"/>' % (x, x, h, c, op) for x in range(0, w + 1, step))
    s += "".join('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-opacity="%s"/>' % (y, w, y, c, op) for y in range(0, h + 1, step))
    return s

# ============================================================ COVER ART
def cover_art():
    W, H = 800, 760
    g1, g2, g3 = uid(), uid(), uid()
    defs = lin(g1, VIO, PINK) + lin(g2, CYAN, VIO) + rad(g3, LIME, LIME)
    b = []
    b.append('<circle cx="430" cy="360" r="330" fill="url(#%s)" opacity=".18"/>' % g3)
    b.append('<circle cx="430" cy="380" r="250" fill="url(#%s)"/>' % g1)
    b.append('<circle cx="430" cy="380" r="250" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="4 14" transform="rotate(10 430 380)" opacity=".9"/>' % LIME)
    b.append('<circle cx="430" cy="380" r="300" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="2"/>')
    # orbit chips
    for ang, ic, col in [(-140, "chat", LIME), (-60, "image", CYAN), (20, "doc", AMBER), (110, "cal", CORAL), (190, "bulb", MINT)]:
        a = math.radians(ang)
        x = 430 + 300 * math.cos(a); y = 380 + 300 * math.sin(a)
        b.append('<g transform="translate(%.0f,%.0f)"><rect x="-36" y="-36" width="72" height="72" rx="20" fill="%s"/><g transform="translate(-20,-20) scale(.625)">%s</g></g>' % (x, y, col, icon(ic, INK, col)))
    # prompt window
    b.append('<g transform="rotate(-6 210 520)">')
    b.append(window(40, 430, 330, 190, WHITE, INK, 20, ""))
    b.append(t(350, 490, 22, "تصرّف كخبير...", INK, 800, "end"))
    b.append(lines(70, 508, 280, 3, 18, "#CFC6EE", 8, .55))
    b.append('<rect x="70" y="566" width="120" height="34" rx="17" fill="%s"/>' % VIO + t(130, 589, 17, "إرسال ↵", WHITE, 800))
    b.append('</g>')
    b.append(bot(360, 200, 1.55, INK, INK, LIME, "happy"))
    # answer bubble
    b.append('<g transform="rotate(5 660 210)">' + bubble(560, 120, 220, 120, LIME, "left") + lines(585, 150, 170, 3, 22, INK, 9, .5) + '</g>')
    for (x, y, s, c) in [(120, 140, 22, LIME), (700, 520, 28, CYAN), (90, 300, 12, WHITE), (740, 360, 14, PINK), (560, 690, 16, LIME)]:
        b.append(sparkle(x, y, s, c))
    return svg(W, H, "".join(b), defs)

# ============================================================ BACK COVER ART
def back_art():
    W, H = 800, 360
    b = []
    for i, (ic, col) in enumerate([("mask", LIME), ("map", CYAN), ("target", PINK), ("fence", AMBER), ("mega", MINT), ("layout", CORAL)]):
        x = 40 + i * 125
        b.append('<rect x="%d" y="40" width="105" height="105" rx="28" fill="%s"/>' % (x, col))
        b.append('<g transform="translate(%d,60) scale(1)">%s</g>' % (x + 20, icon(ic, INK, col)))
    b.append(bot(355, 195, .7, VIO, INK, LIME, "wow", arms=False))
    return svg(W, H, "".join(b))

# ============================================================ CHAPTER OPENERS
def opener_art(n):
    W, H = 800, 800
    b = []
    if n == 0:  # intro: lab -> phone
        b.append('<circle cx="400" cy="400" r="280" fill="%s" opacity=".15"/>' % LIME)
        b.append('<rect x="260" y="120" width="280" height="540" rx="46" fill="%s" stroke="%s" stroke-width="10"/>' % (WHITE, INK))
        b.append('<rect x="350" y="138" width="100" height="22" rx="11" fill="%s"/>' % INK)
        b.append(bubble(290, 200, 200, 70, SKY, "right") + lines(310, 220, 160, 2, 18, VIO, 8))
        b.append(bubble(310, 300, 210, 110, LIME, "left") + lines(330, 322, 170, 4, 20, INK, 8, .5))
        b.append(bubble(290, 440, 190, 60, SKY, "right") + lines(310, 462, 150, 1, 18, VIO, 8, 1))
        b.append(bot(470, 470, .95, VIO, INK, LIME, "happy"))
        b.append(person(110, 360, 1.05, CORAL, SKIN, HAIR, "short", "wave"))
        for x, y, s, c in [(140, 160, 26, LIME), (650, 200, 20, CYAN), (680, 640, 30, PINK), (120, 700, 16, WHITE)]:
            b.append(sparkle(x, y, s, c))
    elif n == 1:  # entry: bot + bubbles + globe
        b.append('<circle cx="400" cy="430" r="270" fill="%s" opacity=".9"/>' % VIO)
        for i in range(5):
            b.append('<ellipse cx="400" cy="430" rx="%d" ry="270" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="3"/>' % (60 + i * 52, LIME))
        b.append('<ellipse cx="400" cy="430" rx="270" ry="90" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="3"/>' % LIME)
        b.append(bot(300, 300, 1.7, LIME, INK, VIO, "happy"))
        b.append(bubble(70, 120, 250, 110, WHITE, "right") + t(195, 190, 56, "؟", VIO, 900))
        b.append(bubble(500, 90, 240, 120, CORAL, "left") + lines(530, 120, 180, 3, 24, WHITE, 10, .5))
    elif n == 2:  # anatomy: exploded prompt blocks
        cols = [LIME, CYAN, PINK, AMBER, MINT, CORAL]
        icns = ["mask", "map", "target", "fence", "mega", "layout"]
        for i in range(6):
            y = 110 + i * 100
            off = (i % 2) * 70
            b.append('<rect x="%d" y="%d" width="480" height="78" rx="22" fill="%s" transform="rotate(%d 400 %d)"/>' % (150 + off, y, cols[i], -4 + (i % 3) * 3, y + 39))
            b.append('<g transform="translate(%d,%d) scale(.85)">%s</g>' % (560 + off, y + 12, icon(icns[i], INK, cols[i])))
            b.append(lines(190 + off, y + 26, 330, 2, 22, INK, 9, .6))
        b.append(sparkle(110, 120, 30, WHITE) + sparkle(700, 720, 26, LIME))
    elif n == 3:  # techniques: steps + brain
        b.append('<circle cx="560" cy="270" r="170" fill="%s"/>' % CYAN)
        b.append('<g transform="translate(445,155) scale(3.6)">%s</g>' % icon("brain", INK, CYAN))
        for i in range(4):
            x = 80 + i * 130; y = 640 - i * 110
            b.append('<rect x="%d" y="%d" width="120" height="%d" rx="18" fill="%s"/>' % (x, y, 760 - y, [LIME, PINK, AMBER, WHITE][i]))
            b.append(t(x + 60, y + 70, 64, str(i + 1), INK, 900))
        b.append(bot(80, 380, .95, PINK, INK, LIME, "think"))
    elif n == 4:  # productivity desk
        b.append('<rect x="60" y="560" width="680" height="30" rx="15" fill="%s"/>' % AMBER)
        b.append('<rect x="210" y="250" width="380" height="260" rx="20" fill="%s" stroke="%s" stroke-width="10"/>' % (WHITE, INK))
        b.append('<path d="M170,560 l40,-50 h380 l40,50z" fill="%s"/>' % INK)
        b.append(lines(240, 290, 320, 3, 26, VIO, 12, .55))
        for i in range(3):
            for j in range(3):
                b.append('<rect x="%d" y="%d" width="90" height="40" rx="8" fill="%s"/>' % (250 + i * 104, 390 + j * 0, [LIME, PINK, CYAN][i]))
        b.append('<rect x="80" y="380" width="90" height="180" rx="10" fill="%s"/><rect x="95" y="360" width="70" height="200" rx="10" fill="%s"/>' % (CORAL, CYAN))
        b.append('<g transform="translate(600,330) scale(2.4)">%s</g>' % icon("clock", WHITE, INK))
        b.append('<g transform="translate(560,120) scale(2.2)">%s</g>' % icon("cal", LIME, INK))
        b.append(bot(90, 110, .9, VIO, INK, LIME, "happy"))
    elif n == 5:  # images: frames + brush
        b.append(img_scene("lake", 120, 120, 560, 380, frame=True))
        b.append('<g transform="rotate(-8 230 560)">' + img_scene("coffee", 70, 430, 300, 260, frame=True) + '</g>')
        b.append('<g transform="rotate(7 590 580)">' + img_scene("rabbit", 440, 440, 300, 260, frame=True) + '</g>')
        b.append('<g transform="translate(560,40) scale(2.4)">%s</g>' % icon("wand", LIME, INK))
        b.append(sparkle(90, 90, 30, LIME) + sparkle(720, 720, 24, WHITE))
    elif n == 6:  # mistakes: magnifier on wrong text
        b.append(window(90, 140, 520, 420, WHITE, INK, 24))
        for i in range(6):
            y = 220 + i * 50
            b.append(lines(130, y, 440, 1, 0, "#D8D2EA", 14, 1))
        b.append('<rect x="250" y="315" width="250" height="26" rx="13" fill="%s" opacity=".85"/>' % CORAL)
        b.append('<circle cx="420" cy="330" r="130" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="24"/>' % (CYAN, INK))
        b.append('<path d="M510,425 l140,140" stroke="%s" stroke-width="40" stroke-linecap="round"/>' % INK)
        b.append('<g transform="translate(560,600) scale(2.2)">%s</g>' % icon("warn", AMBER, INK))
        b.append(bot(110, 560, .8, CORAL, INK, LIME, "confused"))
    elif n == 7:  # library shelves
        for r in range(3):
            y = 170 + r * 190
            b.append('<rect x="70" y="%d" width="660" height="18" rx="9" fill="%s"/>' % (y + 150, WHITE))
            x = 90
            rnd = random.Random(r)
            while x < 700:
                w = rnd.choice([44, 54, 64, 76])
                h = rnd.choice([110, 130, 145])
                c = rnd.choice([LIME, CYAN, PINK, AMBER, VIO, MINT, CORAL])
                b.append('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="%s"/>' % (x, y + 150 - h, w, h, c))
                b.append('<rect x="%d" y="%d" width="%d" height="8" rx="4" fill="%s" opacity=".5"/>' % (x + 8, y + 170 - h, w - 16, INK))
                x += w + 10
        b.append('<circle cx="660" cy="110" r="70" fill="%s"/>' % LIME + t(660, 135, 70, "35", INK, 900))
    return svg(W, H, "".join(b))

# ============================================================ PICTURE SCENES (chapter 5 results)
def img_scene(kind, x=0, y=0, w=400, h=300, frame=False, quality="strong"):
    """Painted scenes inside a clip rect; returns group (not full svg)."""
    cid = uid("c")
    g = []
    g.append('<clipPath id="%s"><rect x="%s" y="%s" width="%s" height="%s" rx="18"/></clipPath>' % (cid, x, y, w, h))
    inner = []
    sx = w / 400.0; sy = h / 300.0
    def T(s):
        return '<g transform="translate(%s,%s) scale(%s,%s)">%s</g>' % (x, y, sx, sy, s)
    d1, d2, d3 = uid(), uid(), uid()
    if kind == "coffee" and quality == "weak":
        s = ('<rect width="400" height="300" fill="#E9E9E9"/><rect y="200" width="400" height="100" fill="#D3D3D3"/>'
             '<path d="M150,140 h90 v50 q0,40 -45,40 q-45,0 -45,-40z" fill="#FFFFFF" stroke="#999" stroke-width="3"/>'
             '<path d="M240,155 q30,0 25,25 q-5,18 -28,12" stroke="#999" stroke-width="6" fill="none"/>'
             '<ellipse cx="195" cy="232" rx="80" ry="10" fill="#bbb"/>')
    elif kind == "coffee":
        s = ('<defs>%s%s%s</defs>' % (lin(d1, "#FFE2A8", "#F7A35C", 0, 1), lin(d2, "#8A5A3C", "#5B3A26", 0, 1), rad(d3, "#FFF4D0", "#FFF4D0")) +
             '<rect width="400" height="300" fill="url(#%s)"/>' % d1 +
             '<rect x="0" y="0" width="400" height="200" fill="#8FC27A" opacity=".55"/>'
             '<circle cx="60" cy="70" r="50" fill="#6FA35C" opacity=".6"/><circle cx="330" cy="60" r="70" fill="#6FA35C" opacity=".5"/><circle cx="200" cy="40" r="40" fill="#A7D08F" opacity=".6"/>'
             '<circle cx="320" cy="40" r="60" fill="url(#%s)" opacity=".9"/>' % d3 +
             '<rect x="0" y="0" width="400" height="200" fill="#FFF" opacity=".25"/>'
             '<rect y="195" width="400" height="105" fill="url(#%s)"/>' % d2 +
             '<path d="M0,205 h400 M0,240 h400 M0,272 h400" stroke="#4A2E1E" stroke-width="2" opacity=".5"/>'
             # book
             '<path d="M40,250 q55,-22 110,0 l0,-30 q-55,-20 -110,0z" fill="#FBF3E4"/><path d="M95,232 v18" stroke="#C9B89C" stroke-width="2"/>'
             '<path d="M40,250 q55,-22 110,0" stroke="#C9B89C" stroke-width="3" fill="none"/>'
             # cup
             '<ellipse cx="225" cy="258" rx="70" ry="14" fill="#3A2416" opacity=".45"/>'
             '<path d="M180,200 h90 l-8,52 q-37,14 -74,0z" fill="#FFFFFF"/>'
             '<path d="M186,214 h78" stroke="#D4A017" stroke-width="5"/><path d="M190,238 h70" stroke="#D4A017" stroke-width="3"/>'
             '<ellipse cx="225" cy="201" rx="45" ry="8" fill="#6B3E1F"/>'
             '<path d="M210,190 q-14,-24 4,-44 q14,-18 -2,-40" stroke="#FFFFFF" stroke-width="6" fill="none" opacity=".7" stroke-linecap="round"/>'
             '<path d="M238,188 q12,-22 -4,-40 q-12,-16 4,-36" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>'
             # jasmine
             '<g transform="translate(330,228)">' + "".join('<ellipse cx="0" cy="-10" rx="7" ry="13" fill="#FFFFFF" transform="rotate(%d)"/>' % a for a in range(0, 360, 72)) +
             '<circle r="5" fill="#F7C948"/></g>'
             '<path d="M300,250 q20,-6 30,-20" stroke="#4F8A3C" stroke-width="4" fill="none"/>')
    elif kind == "rabbit" and quality == "weak":
        s = ('<rect width="400" height="300" fill="#DCE5D2"/>'
             '<rect x="40" y="60" width="16" height="200" fill="#7B8B6F"/><circle cx="48" cy="60" r="44" fill="#9DAF8D"/>'
             '<rect x="330" y="50" width="16" height="210" fill="#7B8B6F"/><circle cx="338" cy="60" r="50" fill="#9DAF8D"/>'
             '<ellipse cx="200" cy="230" rx="40" ry="30" fill="#A8A29A"/><circle cx="200" cy="188" r="24" fill="#A8A29A"/>'
             '<ellipse cx="190" cy="152" rx="6" ry="22" fill="#A8A29A"/><ellipse cx="210" cy="152" rx="6" ry="22" fill="#A8A29A"/>')
    elif kind == "rabbit":
        s = ('<defs>%s</defs>' % lin(d1, "#FFF6D8", "#CFEFFF", 0, 1) +
             '<rect width="400" height="300" fill="url(#%s)"/>' % d1 +
             '<circle cx="340" cy="50" r="30" fill="#FFE37A" opacity=".9"/>'
             '<path d="M0,180 q100,-40 200,-10 q100,30 200,-20 v150 h-400z" fill="#BFE6A6"/>'
             '<path d="M150,300 q30,-90 60,-130 q30,40 60,130z" fill="#F4E3B5"/>'
             + "".join('<g transform="translate(%d,%d)"><rect x="-6" y="0" width="12" height="120" fill="#8E6B4A"/><circle cx="0" cy="-10" r="%d" fill="%s" opacity=".9"/></g>' % (xx, 70, rr, cc)
                       for xx, rr, cc in [(30, 46, "#7CC47F"), (95, 36, "#9AD58A"), (310, 40, "#7CC47F"), (375, 48, "#9AD58A")]) +
             "".join('<circle cx="%d" cy="%d" r="6" fill="%s"/><circle cx="%d" cy="%d" r="2.5" fill="#FFD447"/>' % (xx, yy, cc, xx, yy)
                     for xx, yy, cc in [(60, 250, "#FF7BA9"), (100, 270, "#FFB0D0"), (320, 255, "#B48CFF"), (350, 280, "#FF7BA9"), (40, 285, "#7EC8FF"), (290, 285, "#FFB0D0"), (130, 238, "#B48CFF")]) +
             # rabbit
             '<ellipse cx="205" cy="232" rx="38" ry="32" fill="#FFFFFF"/><circle cx="205" cy="190" r="26" fill="#FFFFFF"/>'
             '<ellipse cx="192" cy="150" rx="8" ry="26" fill="#FFFFFF"/><ellipse cx="192" cy="152" rx="4" ry="18" fill="#FFC6D6"/>'
             '<ellipse cx="218" cy="148" rx="8" ry="26" fill="#FFFFFF" transform="rotate(10 218 148)"/><ellipse cx="218" cy="150" rx="4" ry="18" fill="#FFC6D6" transform="rotate(10 218 150)"/>'
             '<circle cx="196" cy="188" r="3" fill="#2A1B14"/><circle cx="214" cy="188" r="3" fill="#2A1B14"/><path d="M200,198 q5,5 10,0" stroke="#2A1B14" stroke-width="2" fill="none"/>'
             '<circle cx="190" cy="197" r="4" fill="#FFB3C6" opacity=".8"/><circle cx="220" cy="197" r="4" fill="#FFB3C6" opacity=".8"/>'
             '<path d="M180,212 q25,14 50,0 l2,10 q-27,12 -54,0z" fill="#E6352B"/><path d="M222,218 l10,24 l-10,-2z" fill="#E6352B"/>'
             # basket
             '<path d="M150,236 h40 l-5,26 h-30z" fill="#C98B4A"/><path d="M152,236 q18,-22 36,0" stroke="#A86E33" stroke-width="3" fill="none"/>'
             '<path d="M160,236 l-4,-14 M170,236 l2,-16 M180,236 l6,-12" stroke="#FF8A1E" stroke-width="5" stroke-linecap="round"/>'
             # butterflies
             '<g transform="translate(110,130)"><ellipse cx="-6" cy="0" rx="7" ry="10" fill="#FF7BA9"/><ellipse cx="6" cy="0" rx="7" ry="10" fill="#FFB0D0"/></g>'
             '<g transform="translate(290,120)"><ellipse cx="-6" cy="0" rx="7" ry="10" fill="#8FD3FF"/><ellipse cx="6" cy="0" rx="7" ry="10" fill="#B48CFF"/></g>')
    elif kind == "honey" and quality == "weak":
        s = ('<rect width="400" height="300" fill="#E4E0D8"/>'
             '<rect x="160" y="110" width="80" height="120" rx="12" fill="#C89A3A" opacity=".8"/><rect x="155" y="96" width="90" height="20" rx="6" fill="#8D8D8D"/>')
    elif kind == "honey":
        s = ('<defs>%s%s</defs>' % (lin(d1, "#FFFDF7", "#F3EBDD", 0, 1), lin(d2, "#FFC93C", "#E08A00", 1, 1)) +
             '<rect width="400" height="300" fill="url(#%s)"/>' % d1 +
             '<circle cx="80" cy="60" r="90" fill="#FFF" opacity=".7"/>'
             '<path d="M40,240 h320 l20,40 h-360z" fill="#9C6B3F"/><path d="M40,240 h320" stroke="#7A5230" stroke-width="4"/>'
             '<ellipse cx="200" cy="246" rx="70" ry="10" fill="#6E4A2A" opacity=".5"/>'
             '<rect x="150" y="105" width="100" height="140" rx="22" fill="url(#%s)"/>' % d2 +
             '<rect x="150" y="105" width="100" height="140" rx="22" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="4"/>'
             '<rect x="162" y="120" width="14" height="100" rx="7" fill="#FFFFFF" opacity=".55"/>'
             '<rect x="146" y="86" width="108" height="26" rx="8" fill="#F5F0E6" stroke="#D8CDB8" stroke-width="2"/>'
             '<rect x="178" y="150" width="60" height="40" rx="8" fill="#FBF6EC" opacity=".9"/><path d="M190,170 h36" stroke="#B87F1B" stroke-width="4"/>'
             # dipper
             '<path d="M270,240 l70,-60" stroke="#B07A45" stroke-width="10" stroke-linecap="round"/>'
             + "".join('<ellipse cx="%d" cy="%d" rx="10" ry="6" fill="#B07A45" transform="rotate(-40 %d %d)"/>' % (268 + i * 7, 244 - i * 6, 268 + i * 7, 244 - i * 6) for i in range(4)) +
             # wildflowers
             '<path d="M80,240 q-6,-40 10,-70 M100,240 q4,-30 -4,-56 M118,240 q8,-30 20,-44" stroke="#5E8D3E" stroke-width="3" fill="none"/>'
             '<circle cx="90" cy="168" r="9" fill="#B48CFF"/><circle cx="96" cy="182" r="7" fill="#FFFFFF"/><circle cx="138" cy="194" r="8" fill="#FFD447"/><circle cx="90" cy="168" r="3" fill="#FFD447"/>')
    elif kind == "lake" and quality == "weak":
        s = ('<rect width="400" height="300" fill="#BFD6E8"/><path d="M0,190 l90,-70 l70,50 l80,-80 l160,100 v110 h-400z" fill="#7FA36E"/>'
             '<rect y="210" width="400" height="90" fill="#6B9AC4"/>')
    elif kind == "lake":
        s = ('<defs>%s%s</defs>' % (lin(d1, "#5B3BA8", "#FF9A5A", 0, 1), lin(d2, "#FF9A5A", "#3E2A86", 0, 1)) +
             '<rect width="400" height="190" fill="url(#%s)"/>' % d1 +
             '<circle cx="200" cy="168" r="38" fill="#FFD37A"/>'
             '<path d="M0,190 l70,-80 l50,40 l60,-90 l60,70 l50,-40 l110,100z" fill="#3F7A5A"/>'
             '<path d="M0,190 l70,-80 l30,24 l-40,56z M180,60 l60,70 l-30,60 l-60,0z" fill="#2E5E45" opacity=".8"/>'
             '<rect y="190" width="400" height="110" fill="url(#%s)"/>' % d2 +
             '<path d="M0,190 l70,70 l50,-34 l60,80 l60,-62 l50,36 l110,-90z" fill="#3F7A5A" opacity=".35"/>'
             '<ellipse cx="200" cy="212" rx="34" ry="8" fill="#FFD37A" opacity=".6"/>'
             + "".join('<rect x="%d" y="%d" width="%d" height="3" rx="1.5" fill="#FFE6B0" opacity=".55"/>' % (150 + (i * 23) % 100, 222 + i * 9, 40 + (i * 13) % 40) for i in range(7)) +
             '<path d="M300,262 h56 l-10,12 h-38z" fill="#6A3E1E"/><path d="M328,262 v-30 l16,26z" fill="#FBF3E4"/>')
    elif kind == "cat":
        s = ('<defs>%s</defs>' % lin(d1, "#2B2950", "#5A4B8A", 0, 1) +
             '<rect width="400" height="300" fill="url(#%s)"/>' % d1 +
             '<rect x="60" y="30" width="280" height="190" rx="10" fill="#7C8FC9" opacity=".5" stroke="#3B2A1E" stroke-width="10"/>'
             '<path d="M200,30 v190 M60,125 h280" stroke="#3B2A1E" stroke-width="8"/>'
             + "".join('<path d="M%d,%d l-3,12" stroke="#CFE3FF" stroke-width="2" stroke-linecap="round" opacity=".8"/>' % (70 + (i * 37) % 260, 40 + (i * 53) % 170) for i in range(30)) +
             '<rect y="220" width="400" height="80" fill="#6B4226"/><circle cx="330" cy="60" r="40" fill="#FFC870" opacity=".35"/>'
             '<ellipse cx="190" cy="215" rx="60" ry="30" fill="#F08A2E"/><circle cx="148" cy="190" r="28" fill="#F08A2E"/>'
             '<path d="M126,172 l4,-24 l14,16z M156,166 l14,-18 l2,24z" fill="#F08A2E"/>'
             '<path d="M136,190 q5,4 10,0 M154,190 q5,4 10,0" stroke="#2A1B14" stroke-width="2.5" fill="none"/>'
             '<path d="M248,220 q40,0 30,-30" stroke="#F08A2E" stroke-width="12" fill="none" stroke-linecap="round"/>'
             '<path d="M300,222 h40 l-6,-30 h-28z" fill="#FFF3E0"/><path d="M340,200 q14,4 6,16" stroke="#FFF3E0" stroke-width="4" fill="none"/>')
    inner.append(T(s))
    g.append('<g clip-path="url(#%s)">%s</g>' % (cid, "".join(inner)))
    if frame:
        g.append('<rect x="%s" y="%s" width="%s" height="%s" rx="18" fill="none" stroke="%s" stroke-width="10"/>' % (x, y, w, h, WHITE))
    return "".join(g)

def picture(kind, quality="strong", w=400, h=300):
    return svg(400, 300, img_scene(kind, 0, 0, 400, 300, False, quality)).replace('xMidYMid meet', 'xMidYMid slice')

# ---------------- extra topic scenes (polish pass)
def role_demo():
    b = ['<rect width="800" height="330" rx="28" fill="%s"/>' % INK]
    b.append(bubble(250, 20, 300, 56, WHITE, "right") + t(400, 56, 18, "«ماذا آكل على العشاء؟»", INK, 900))
    roles = [("أخصائي تغذية", "طبق متوازن 🥗", LIME, "hijab"), ("طاهٍ سريع", "وصفة 15 دقيقة 🍳", AMBER, "short"), ("معلّم لطفل", "قصة عن الخضار 🥕", CYAN, "bun")]
    for i, (r, a, c, st) in enumerate(roles):
        x = 560 - i * 250
        b.append('<rect x="%d" y="100" width="220" height="210" rx="22" fill="%s"/>' % (x, c))
        b.append('<g transform="translate(%d,118) scale(.5)">%s</g>' % (x + 20, person(0, 0, 1, WHITE, SKIN if i != 1 else SKIN2, HAIR, st)))
        b.append(t(x + 150, 160, 17, r, INK, 900) + '<rect x="%d" y="190" width="120" height="80" rx="14" fill="#fff"/>' % (x + 90))
        b.append(t(x + 150, 236, 14, a, INK, 800))
    return svg(800, 330, "".join(b))

def formats_demo():
    b = ['<rect width="800" height="260" rx="28" fill="%s"/>' % SKY]
    labs = [("جدول", "table"), ("نقاط", "bul"), ("خطوات", "steps"), ("رسالة", "mail")]
    import content7 as _c7
    for i, (lab, k) in enumerate(labs):
        x = 600 - i * 190
        b.append('<g transform="translate(%d,25) scale(.8)">%s</g>' % (x, _c7.mini(k, ["#B79CFF", LIME, CYAN, PINK][i], ["layout", "list", "flag", "mail"][i]).replace('<svg class="ill"', '<svg width="200" height="200"')))
        b.append(t(x + 80, 225, 22, lab, INK, 900))
    return svg(800, 260, "".join(b))

def ask_scene():
    b = ['<rect width="800" height="300" rx="28" fill="%s"/>' % MINT]
    b.append(bot(560, 90, 1.0, VIO, INK, LIME, "think"))
    for i, q in enumerate(["مستواك؟", "وقتك؟", "هدفك؟", "أسلوبك؟", "موعدك؟"]):
        x = 470 - (i % 3) * 120; y = 40 + (i // 3) * 90
        b.append(bubble(x - 50, y, 110, 54, WHITE, "right", 18) + t(x + 5, y + 34, 18, q, INK, 900))
    b.append(person(70, 50, .95, CORAL, SKIN, HAIR, "short", "phone"))
    b.append('<path d="M200,250 q150,40 300,0" stroke="%s" stroke-width="5" fill="none" stroke-dasharray="10 8"/>' % INK)
    b.append(t(350, 290, 16, "أنت تجيب ← هو يصمّم", INK, 800))
    return svg(800, 300, "".join(b))

def lang_scene():
    b = ['<rect width="800" height="280" rx="28" fill="%s"/>' % PINK]
    b.append(person(620, 40, .9, LIME, SKIN2, HAIR, "hijab", "phone"))
    b.append(bot(80, 80, .95, CYAN, INK, LIME, "happy"))
    b.append(bubble(250, 30, 300, 60, WHITE, "left") + t(400, 68, 20, "Hello! How are you?", INK, 800, fam="Mono"))
    b.append(bubble(250, 110, 300, 60, INK, "right") + t(400, 148, 20, "I am fine, thanks!", LIME, 800, fam="Mono"))
    b.append('<rect x="290" y="195" width="220" height="44" rx="22" fill="%s"/>' % LIME + t(400, 224, 18, "✓ ممتاز! جملة صحيحة", INK, 900))
    return svg(800, 280, "".join(b))

def sched_blocks():
    blocks = [(60, "غداء", AMBER), (60, "مراجعة", VIO), (15, "☕", WHITE), (60, "مراجعة", VIO), (60, "رياضة", LIME), (90, "عائلة", PINK), (90, "تحضير", CYAN), (30, "🌙", WHITE)]
    tot = sum(m for m, _, _ in blocks); x = 770; b = ['<rect width="800" height="150" rx="26" fill="%s"/>' % INK]
    for m, lab, c in blocks:
        w = 740.0 * m / tot
        x -= w
        b.append('<rect x="%.1f" y="40" width="%.1f" height="60" rx="10" fill="%s"/>' % (x + 2, w - 4, c) + t(x + w / 2, 77, 15, lab, INK, 900))
    b.append(t(770, 128, 15, "2:00 ظهراً", "#B9AEF0", 800, "end") + t(30, 128, 15, "10:00 مساءً", "#B9AEF0", 800, "start"))
    return svg(800, 150, "".join(b))

def days14():
    b = ['<rect width="800" height="230" rx="28" fill="%s"/>' % INK]
    for i in range(14):
        x = 740 - (i % 7) * 100; y = 60 + (i // 7) * 90
        c = LIME if i < 9 else "#2A2350"
        b.append('<circle cx="%d" cy="%d" r="32" fill="%s"/>' % (x, y, c) + t(x, y + 8, 22, str(i + 1), INK if i < 9 else "#8F88B5", 900, fam="Mono"))
        if i % 7 != 6:
            b.append('<path d="M%d,%d h-36" stroke="#2A2350" stroke-width="5"/>' % (x - 32, y))
    b.append('<g transform="translate(20,90) scale(1.0)">%s</g>' % icon("star", AMBER))
    return svg(800, 230, "".join(b))

def study_mail_strip():
    b = ['<rect width="800" height="170" rx="26" fill="%s"/>' % CORAL]
    for i, (ic, lab) in enumerate([("book", "درس طويل"), ("list", "5 نقاط + اختبار"), ("mail", "اعتذار مرتبك"), ("check", "بريد مهذب جاهز")]):
        x = 610 - i * 190
        b.append('<rect x="%d" y="25" width="160" height="120" rx="20" fill="%s"/>' % (x, "#fff" if i % 2 else "#FFD2CC") + '<g transform="translate(%d,35) scale(.8)">%s</g>' % (x + 54, icon(ic, INK)) + t(x + 80, 128, 17, lab, INK, 900))
        if i % 2 == 0:
            b.append('<path d="M%d,85 h-22" stroke="#fff" stroke-width="7"/><path d="M%d,85 l12,-9 v18z" fill="#fff"/>' % (x - 4, x - 30))
    return svg(800, 170, "".join(b))
