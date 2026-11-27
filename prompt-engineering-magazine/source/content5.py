# -*- coding: utf-8 -*-
from book import *

FIVE = [("box", "الموضوع الرئيسي", "Subject", "ما هو الشيء أو الشخص الأساسي في الصورة؟ كن محدداً: بدلاً من «قطة»، قل «قطة برتقالية صغيرة نائمة داخل سلة من القش».", LIME),
        ("home", "البيئة والخلفية", "Environment & Background", "أين يوجد هذا الموضوع؟ وماذا يحيط به؟ مثل: «على طاولة خشبية في مقهى هادئ، وخلفها نافذة زجاجية تتساقط عليها قطرات المطر».", CYAN),
        ("bulb", "الإضاءة والأجواء", "Lighting & Mood", "الإضاءة هي التي تصنع جمال الصورة ومشاعرها! مثل: «إضاءة شمس الصباح الذهبية الدافئة»، أو «إضاءة مسائية هادئة ومريحة».", AMBER),
        ("pen", "الأسلوب الفني", "Art Style", "هل تريدها صورة فوتوغرافية واقعية، أم رسمة كرتونية لكتب الأطفال، أم لوحة بالألوان المائية، أم تصميماً بسيطاً بألوان هادئة؟", PINK),
        ("eye", "زاوية الكاميرا واللقطة", "Camera Angle & Framing", "مثل: «لقطة قريبة تُظهر التفاصيل»، أو «لقطة واسعة تُظهر المكان بالكامل»، أو «تصوير من الأعلى (مثالي لصور الطعام والقهوة)».", MINT)]

def phone_describe():
    b = ['<rect width="800" height="300" rx="28" fill="%s"/>' % INK]
    b.append(person(60, 30, .95, PINK, SKIN, HAIR, "short", "phone"))
    b.append('<path d="M200,120 q60,-30 120,0 q60,30 120,0" stroke="%s" stroke-width="5" fill="none" stroke-dasharray="10 10"/>' % LIME)
    b.append(person(590, 40, .9, CYAN, SKIN2, HAIR, "hijab", "phone"))
    b.append('<rect x="582" y="66" width="70" height="14" rx="7" fill="%s"/>' % INK)  # closed eyes band
    b.append(bubble(250, 150, 300, 120, WHITE, "left"))
    b.append(t(530, 190, 17, "«قطة برتقالية... نافذة ممطرة...", INK, 800, "end"))
    b.append(t(530, 220, 17, "إضاءة دافئة... لقطة قريبة»", INK, 800, "end"))
    b.append('<g transform="translate(270,170) scale(.7)">%s</g>' % icon("chat", VIO))
    return svg(800, 300, "".join(b))

def five_breakdown():
    """sample image with callouts for the five elements"""
    b = ['<rect width="800" height="440" rx="28" fill="%s"/>' % SKY]
    b.append(img_scene("cat", 230, 40, 340, 260, frame=True))
    pins = [(330, 240, 0), (300, 90, 1), (530, 80, 2), (470, 150, 3), (530, 260, 4)]
    for x, y, k in pins:
        c = FIVE[k][4]
        b.append('<circle cx="%d" cy="%d" r="16" fill="%s" stroke="%s" stroke-width="4"/>' % (x, y, c, INK) + t(x, y + 6, 16, str(k + 1), INK, 900))
    for k, (ic, a, e, d, c) in enumerate(FIVE):
        x = 30 + k * 152
        b.append('<rect x="%d" y="320" width="140" height="100" rx="18" fill="%s"/>' % (x, c) +
                 '<circle cx="%d" cy="320" r="16" fill="%s"/>' % (x + 70, INK) + t(x + 70, 326, 16, str(k + 1), c, 900) +
                 t(x + 70, 368, 17, a, INK, 900) + t(x + 70, 395, 11, e.split(" &")[0], INK, 700, fam="Mono"))
    return svg(800, 440, "".join(b))

def pair_page(n, title, weak, strong, kind, chips, strong_cap):
    imgs = ('<div style="display:grid;grid-template-columns:1fr 1.9fr;gap:4mm;height:100%%">'
            '<div style="display:flex;flex-direction:column;gap:2mm"><span class="badge w">قبل: «%s»</span><div style="flex:1;border-radius:4mm;overflow:hidden;filter:saturate(.6)">%s</div>'
            '<div style="font:700 8.5pt/1.5 Cairo;color:#8A84A3">صورة عامة بلا روح: لا إضاءة، لا مكان، لا أسلوب.</div></div>'
            '<div style="display:flex;flex-direction:column;gap:2mm"><span class="badge s">بعد: الأمر الواضح ✓</span><div style="flex:1;border-radius:4mm;overflow:hidden;box-shadow:0 0 0 1.2mm %s">%s</div></div></div>') % (
        esc(weak.rstrip(".")), picture(kind, "weak"), PINK, picture(kind, "strong"))
    chip_html = '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm">%s</div>' % "".join(
        '<div style="background:%s;border-radius:3.5mm;padding:2.4mm 2.6mm"><div style="display:flex;align-items:center;gap:1.5mm;font:900 8.8pt Cairo"><span style="width:5.5mm;height:5.5mm">%s</span>%s</div><div style="font:600 8.4pt/1.5 Plex;margin-top:.8mm">%s</div></div>' % (
            FIVE[k][4], icon_svg(FIVE[k][0], INK), FIVE[k][1], esc(v)) for k, v in chips)
    return (H3(title) +
            ROW(PROMPT(weak, "weak"), PROMPT(strong, "strong"), ratio=[1, 2.3], gap=4) +
            FIG(imgs, 140, "نتيجة تقريبية: %s" % strong_cap, alt=strong_cap) + '<div class="mt4"></div>' +
            '<div style="font:900 10.5pt Cairo;margin-bottom:2mm">🔍 لماذا نجح الأمر؟ العناصر الخمسة داخل الوصف:</div>' + REC("bul", items=["**%s:** %s" % (FIVE[k][1], v) for k, v in chips]) + chip_html)

def pages():
    opener(5)
    reset()
    body = (KICK("الإبداع البصري للجميع") + H1("من خيالك إلى صورة في ثوانٍ") +
            P("اليوم يستطيع أي شخص — **دون أن يمسك فرشاة رسم أو يتعلّم برامج التصميم المعقدة** — أن يحوّل فكرة في خياله إلى صورة جاهزة خلال ثوانٍ: سواء كانت بطاقة تهنئة عائلية، أو رسمة توضيحية لقصة أطفال، أو صورة لمنتج منزلي صغير، أو حتى خلفية جميلة لهاتفه.", "lead") +
            H2("الفرق بين أوامر النصوص وأوامر الصور", 1) +
            TABLE(["وجه المقارنة", "أوامر النصوص", "أوامر الصور"], [
                ["طريقة التوجيه", "تعتمد على الحوار والشرح وتحديد الدور والخطوات", "تعتمد على الوصف البصري المباشر لما تراه العين"],
                ["الكلمات الفعّالة", "أفعال مثل: اشرح، لخّص، قارن، اقترح", "صفات بصرية: ألوان، إضاءة، مكان، تعابير، زاوية تصوير"],
                ["التعامل مع المفاهيم", "تفهم الأفكار المجردة بسهولة (مثل: النجاح، الأمل)", "تحتاج لتحويل الفكرة إلى مشهد مرئي (مثل: شخص يبتسم فوق قمة جبل عند شروق الشمس)"]]) +
            '<div class="mt4"></div>' +
            ROW(FIG(svg(400, 300, '<rect width="400" height="300" rx="24" fill="#F0EFF3"/>' + t(200, 140, 40, "«النجاح»", "#9C97AE", 900) + t(200, 190, 18, "فكرة مجردة… ماذا سيرسم؟", "#9C97AE", 700)), 48, "فكرة مجردة", alt="فكرة مجردة"),
                FIG(svg(400, 300, '<defs>%s</defs><rect width="400" height="300" fill="url(#sunr)"/>' % lin("sunr", "#FFB36B", "#7A4BD8", 0, 1) +
                        '<circle cx="280" cy="170" r="50" fill="#FFE27A"/><path d="M0,300 l140,-170 l60,60 l70,-50 l130,160z" fill="#3E2A6E"/>' +
                        person(118, 64, .42, LIME, SKIN, HAIR, "short", "wave")), 48, "مشهد مرئي: شخص يبتسم فوق قمة جبل عند الشروق", alt="شخص فوق قمة جبل عند الشروق"), gap=4) +
            '<div class="mt2"></div>' +
            CALL("القاعدة البسيطة", "في أوامر الصور، **تخيّل أنك تصف مشهداً لصديقك عبر الهاتف وهو مغمض العينين**؛ كلما وصفتَ له الأشياء والألوان والإضاءة بوضوح، استطاع الذكاء الاصطناعي رسمها بدقة أكبر.", cls="ink", ic="eye") +
            '<div class="mt2"></div>' + FIG(phone_describe(), 44, "صِف المشهد كأن صديقك لا يراه", alt="وصف مشهد عبر الهاتف"))
    add(5, body)

    reset()
    body = (KICK("وصفة الصورة") + H2("العناصر الخمسة لوصف صورة ناجحة", 2) +
            FIG(five_breakdown(), 98, "كل رقم في الصورة يقابل عنصراً من العناصر الخمسة", alt="العناصر الخمسة على صورة") + '<div class="mt4"></div>' +
            STEPS([("%s (%s)" % (a, e), d) for ic, a, e, d, c in FIVE], cols=1, ics=[f[0] for f in FIVE]))
    add(5, body)

    EXS = [
        ("المثال الأول: بطاقة تهنئة أو مشهد دافئ", "صورة فنجان قهوة في الصباح.",
         "صورة فوتوغرافية واقعية لفنجان قهوة عربي يتصاعد منه بخار خفيف، موضوع على طاولة خشبية بجانب كتاب مفتوح وزهرة ياسمين، في شرفة منزل تطل على حديقة خضراء، مع إضاءة شمس الصباح الدافئة، بلقطة قريبة تركز على الفنجان وتجعل الخلفية ناعمة وضبابية.",
         "coffee", [(0, "فنجان قهوة عربي ببخار خفيف"), (1, "طاولة خشبية، كتاب، ياسمين، شرفة"), (2, "شمس الصباح الدافئة"), (3, "صورة فوتوغرافية واقعية"), (4, "لقطة قريبة وخلفية ضبابية")],
         "فنجان قهوة عربي وكتاب وياسمين في شرفة صباحية"),
        ("المثال الثاني: رسمة لقصة أطفال", "أرنب في الغابة.",
         "رسمة لطيفة بأسلوب قصص الأطفال والألوان المائية لأرنب أبيض صغير يرتدي وشاحاً أحمر ويحمل سلة جزر، يقف مبتسماً في ممر وسط غابة مشمسة مليئة بالزهور الملونة والفراشات، بأجواء مبهجة ودافئة وإضاءة ناعمة.",
         "rabbit", [(0, "أرنب أبيض بوشاح أحمر وسلة جزر"), (1, "ممر في غابة بزهور وفراشات"), (2, "أجواء مبهجة وإضاءة ناعمة"), (3, "قصص الأطفال والألوان المائية"), (4, "يقف مبتسماً في منتصف الممر")],
         "أرنب بوشاح أحمر وسلة جزر في غابة مشمسة"),
        ("المثال الثالث: صورة لمنتج منزلي صغير", "صورة برطمان عسل.",
         "تصوير احترافي لمنتج: برطمان زجاجي شفاف مملوء بعسل طبيعي ذهبي لامع، موضوع على قطعة خشب ريفية بجانب ملعقة خشبية وبعض الزهور البرية، على خلفية فاتحة ونظيفة، مع إضاءة طبيعية ناعمة تبرز لمعان العسل، بلقطة أمامية واضحة.",
         "honey", [(0, "برطمان زجاجي بعسل ذهبي لامع"), (1, "خشب ريفي، ملعقة، زهور برية، خلفية فاتحة"), (2, "إضاءة طبيعية ناعمة تبرز اللمعان"), (3, "تصوير احترافي لمنتج"), (4, "لقطة أمامية واضحة")],
         "برطمان عسل ذهبي على خشب ريفي مع ملعقة وزهور برية"),
        ("المثال الرابع: خلفية هادئة للهاتف أو الحاسوب", "منظر طبيعي جميل.",
         "مشهد واسع وهادئ لبحيرة صافية تعكس صورة جبال خضراء وسماء صافية وقت الغروب بألوان برتقالية وبنفسجية ناعمة، بأسلوب لوحة فنية رقمية مريحة للعين، مع قارب خشبي صغير يطفو في زاوية البحيرة.",
         "lake", [(0, "بحيرة صافية وقارب خشبي صغير"), (1, "جبال خضراء تنعكس على الماء"), (2, "غروب برتقالي وبنفسجي ناعم"), (3, "لوحة فنية رقمية مريحة"), (4, "مشهد واسع")],
         "بحيرة تعكس الجبال وقت الغروب مع قارب خشبي")]
    for i, (ttl, w, st, kind, chips, cap) in enumerate(EXS):
        reset()
        head = (KICK("قبل وبعد") + H2("أمثلة عملية لصياغة أوامر صور واضحة", 3)) if i == 0 else KICK("قبل وبعد · مثال %d من 4" % (i + 1))
        add(5, head + pair_page(i + 1, ttl, w, st, kind, chips, cap))

    reset()
    tips = [("لا تزدحم بالتفاصيل الكثيرة", "ركّز على عنصر أو عنصرين رئيسيين فقط في كل صورة حتى لا يتشتت الذكاء الاصطناعي."),
            ("صف ما تريده، لا ما لا تريده", "بدلاً من «حديقة بدون أشخاص»، اكتب: «حديقة هادئة وفارغة تماماً»."),
            ("انتبه للنصوص المكتوبة داخل الصور", "من الأفضل توليد الصورة نظيفة أولاً، ثم إضافة النص العربي عليها لاحقاً عبر أي تطبيق تصميم بسيط في هاتفك."),
            ("اعتمد على التعديل التدريجي", "إذا أعجبتك الصورة بنسبة 80%، اطلب تعديلاً بسيطاً عليها مثل: «اجعل الإضاءة أدفأ» أو «غيّر لون الخلفية».")]
    style_cmp = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;height:100%%;padding:3mm;background:%s">'
                 '<div style="border-radius:3mm;overflow:hidden;position:relative">%s<span class="badge s" style="position:absolute;top:2mm;right:2mm">صورة واقعية</span></div>'
                 '<div style="border-radius:3mm;overflow:hidden;position:relative;filter:saturate(.75) contrast(.9) blur(.25px)">%s<span class="badge s" style="position:absolute;top:2mm;right:2mm;background:#fff">ألوان مائية</span></div></div>') % (
        INK, picture("lake", "strong"), svg(400, 300, '<filter id="wc"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="3"/><feDisplacementMap in="SourceGraphic" scale="14"/></filter><g filter="url(#wc)" opacity=".9">' + img_scene("lake", 0, 0, 400, 300) + '</g>'))
    body = (KICK("نصائح ذهبية") + H2("نصائح لتجنب النتائج المشوهة أو غير المتوقعة", 4) +
            STEPS(tips, cols=2, ics=["target", "check", "doc", "loop"]) + '<div class="mt4"></div>' +
            ROW(FIG(svg(400, 260, '<rect width="400" height="260" rx="24" fill="#F0EFF3"/>' + img_scene("coffee", 30, 30, 160, 200, quality="strong") +
                        '<rect x="210" y="30" width="160" height="200" rx="18" fill="#fff"/>' + t(290, 120, 18, "حديقة بدون", "#9C97AE", 800) + t(290, 150, 18, "أشخاص ✗", CORAL, 900) +
                        t(290, 200, 14, "النفي يربك النموذج", "#9C97AE", 700)), 44, "صف بالإيجاب", alt="صف بالإيجاب"),
                FIG(svg(400, 260, '<rect width="400" height="260" rx="24" fill="%s"/>' % INK + img_scene("honey", 30, 40, 150, 180) +
                        '<path d="M195,130 h30" stroke="%s" stroke-width="6"/><path d="M225,130 l-12,-9 v18z" fill="%s"/>' % (LIME, LIME) + img_scene("honey", 240, 40, 140, 180) +
                        '<rect x="250" y="170" width="120" height="34" rx="8" fill="%s"/>' % LIME + t(310, 194, 17, "عسل بلدي", INK, 900)), 44, "صورة نظيفة أولاً ← ثم أضف النص العربي", alt="إضافة النص لاحقاً"), gap=4) +
            '<div class="mt4"></div>' +
            EX("تمرين الفصل الخامس", ["فكّر في صورة بسيطة تحب رؤيتها (ركن القراءة المفضل، وجبة شهية، أو مشهد من خيالك).",
                                      "اجمع العناصر الخمسة في جملة واحدة وأرسلها لأداة توليد الصور.",
                                      "أعد إرسال الوصف نفسه مرة ثانية مع **تغيير الأسلوب الفني فقط** (مثلاً من «صورة واقعية» إلى «لوحة بالألوان المائية») وشاهد الفارق المدهش!"]) +
            '<div class="mt2"></div>' + FIG(style_cmp, 52, "الوصف نفسه + أسلوب فني مختلف = صورة مختلفة تماماً", alt="المقارنة بين الأسلوب الواقعي والألوان المائية"))
    add(5, body)

    reset()
    body = (FIG(svg(800, 520, '<rect width="800" height="520" rx="30" fill="%s"/>' % PINK +
                    '<g transform="rotate(-5 200 250)">' + img_scene("coffee", 40, 50, 330, 250, frame=True) + '</g>' +
                    '<g transform="rotate(4 600 230)">' + img_scene("rabbit", 430, 40, 330, 250, frame=True) + '</g>' +
                    '<g transform="rotate(3 230 410)">' + img_scene("honey", 70, 300, 300, 190, frame=True) + '</g>' +
                    '<g transform="rotate(-4 590 410)">' + img_scene("lake", 430, 300, 320, 190, frame=True) + '</g>' +
                    sparkle(400, 270, 30, LIME) + sparkle(60, 40, 16, WHITE) + sparkle(760, 500, 16, WHITE)), 128, "معرض الفصل: أربعة أوامر واضحة… أربع نتائج تشبه ما تخيلته", alt="معرض الصور") +
            '<div class="grow"></div>' +
            SUM("خلاصة الفصل الخامس", ["أوامر الصور تعتمد على **الوصف البصري المباشر** لما تراه العين، لا على الشرح النظري أو الأفكار المجردة.",
                                       "العناصر الخمسة لصورة ناجحة هي: **الموضوع الرئيسي، البيئة والخلفية، الإضاءة، الأسلوب الفني، وزاوية الكاميرا**.",
                                       "حافظ على بساطة المشهد، وصف ما تريده بالإيجاب لا بالنفي، وعدّل على الصورة تدريجياً حتى تصل إلى النتيجة التي ترضيك."]))
    add(5, body)
