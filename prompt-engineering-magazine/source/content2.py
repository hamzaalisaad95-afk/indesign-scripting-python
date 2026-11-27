# -*- coding: utf-8 -*-
from book import *

EL = [("mask", "الدور", "Role", LIME), ("map", "السياق", "Context", CYAN), ("target", "المهمة", "Task", PINK),
      ("fence", "القيود", "Constraints", AMBER), ("mega", "النبرة والجمهور", "Tone", MINT), ("layout", "صيغة المخرجات", "Format", "#B79CFF")]

def anatomy():
    segs = [(0, "تصرّف كخبير في تخطيط الرحلات العائلية."), (2, "خطّط لي برنامج رحلة لمدة يومين"),
            (1, "لعائلة مكونة من أب وأم وطفلين (6 و10 سنوات)، نفضل الأماكن المفتوحة والأنشطة الهادئة،"),
            (3, "بميزانية متوسطة ومع تجنّب المشي الطويل وقت الظهيرة."), (4, "اكتب بأسلوب عملي ومباشر،"),
            (5, "ونظّم الخطة في جدول (صباحاً، ظهراً، مساءً).")]
    sp = " ".join('<span style="background:%s;border-radius:1.5mm;padding:.4mm 1.2mm;box-decoration-break:clone;-webkit-box-decoration-break:clone;position:relative">%s<sup style="font:900 6.5pt Cairo;margin-right:.6mm">%d</sup></span>' % (EL[i][3], s, i + 1) for i, s in segs)
    leg = "".join('<span style="display:flex;align-items:center;gap:1.4mm;background:#fff;color:#120E2A;border-radius:5mm;padding:.8mm 2.4mm .8mm 1mm;font:800 8pt Cairo"><span style="width:6mm;height:6mm;border-radius:50%%;background:%s;display:grid;place-items:center;font-size:7.5pt">%d</span>%s <span class="lat" style="color:#6F6A88;font-size:7pt">%s</span></span>' % (c, k + 1, a, e) for k, (_, a, e, c) in enumerate(EL))
    return ('<div style="background:%s;height:100%%;padding:5mm 6mm;display:flex;flex-direction:column;gap:4mm;color:#fff">'
            '<div style="font:900 10pt Cairo;color:%s">🔬 تشريح أمر احترافي حقيقي</div>'
            '<div style="background:#fff;color:%s;border-radius:4mm;padding:4mm 5mm;font:600 10.5pt/2.15 Plex">%s</div>'
            '<div style="display:flex;flex-wrap:wrap;gap:2mm">%s</div></div>') % (INK, LIME, INK, sp, leg)

def els_cards(rng):
    items = [
        ("تحديد الدور أو الشخصية (Role / Persona)", "أخبر الذكاء الاصطناعي «مَن يكون» أثناء الإجابة. عندما تعطيه دوراً محدداً (مثل: معلم مبسّط، خبير تغذية، مدرب مقابلات عمل، أو مخطط رحلات)، فإنه يضبط أسلوبه ومعلوماته تلقائياً ليتحدث بخبرة هذا الدور.", "«تصرّف كأنك أخصائي تغذية يقدّم نصائح عملية للعائلات»."),
        ("توضيح السياق والخلفية (Context)", "اشرح له «ما هو وضعك الحالي» ولماذا تطلب هذه المهمة. كلما فهم الذكاء الاصطناعي ظروفك (وقتك، ميزانيتك، مستواك، أو هدفك)، أصبحت إجابته مفصّلة على مقاس حياتك الفعلية لا مجرد كلام عام.", "«أنا موظف أعمل 8 ساعات يومياً، وليس لديّ وقت طويل للطبخ في المساء، وأريد خفض وزني تدريجياً»."),
        ("تحديد المهمة بدقة (Task)", "هذا هو قلب الأمر؛ استخدم فعلاً واضحاً ومباشراً يحدد «ماذا تريد منه أن يفعل بالضبط» (اكتب، لخّص، قارن، صمّم، اقترح، اشرح، رتّب).", "«اقترح لي خطة وجبات عشاء لخمسة أيام»."),
        ("وضع القيود والحدود (Constraints)", "حدّد «ما الذي تريده وما الذي لا تريده»، مثل عدد الكلمات، الوقت المتاح، المكونات الممنوعة، أو تجنّب المصطلحات المعقدة. القيود تمنع الإجابات الطويلة المملة وتُبقي النتيجة عملية.", "«بشرط ألا يستغرق تحضير أي وجبة أكثر من 20 دقيقة، وبمكونات اقتصادية متوفرة في أي متجر، ودون استخدام منتجات الألبان»."),
        ("تحديد النبرة والجمهور المستهدف (Tone & Audience)", "وضّح «لمن يُوجَّه هذا الكلام» و«كيف تريد أن يبدو أسلوبه» (ودي، رسمي، مشجّع، مبسّط لطفل، أو احترافي لمدير).", "«اكتب بأسلوب مشجّع وبسيط يناسب شخصاً مبتدئاً في الطبخ»."),
        ("تحديد صيغة المخرجات (Output Format)", "اطلب الشكل الذي يسهل عليك قراءته واستخدامه فوراً: جدول منظم، قائمة نقاط، خطوات مرقّمة، رسالة جاهزة للإرسال، أو مقارنة مختصرة.", "«اعرض الخطة في جدول يتضمن: اليوم، اسم الوجبة، المكونات الأساسية، ووقت التحضير»."),
    ]
    rec("steps", items=[("%d. %s" % (k + 1, items[k][0]), items[k][1], items[k][2]) for k in rng])
    out = []
    for k in rng:
        ic, a, e, c = EL[k]
        ttl, txt, eg = items[k]
        out.append('<div style="display:flex;gap:4mm;background:#fff;border-radius:5mm;overflow:hidden;border:.4mm solid #E3DDF0">'
                   '<div style="flex:none;width:30mm;background:%s;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm;padding:3mm 0">'
                   '<div style="font:900 30pt/1 Cairo">%d</div><div style="width:13mm;height:13mm">%s</div><div class="lat" style="color:%s;font-size:7.5pt">%s</div></div>'
                   '<div style="padding:3.5mm 0 3.5mm 4mm"><div style="font:900 12pt/1.35 Cairo;margin-bottom:1mm">%s</div>'
                   '<div style="font:500 9.6pt/1.75 Plex;color:#2B2547">%s</div>'
                   '<div style="margin-top:1.8mm;font:600 9pt/1.65 Plex;background:#F6F3FD;border-right:1.2mm solid %s;border-radius:2mm;padding:1.4mm 2.6mm"><b style="color:%s">مثال: </b>%s</div></div></div>' % (
                       c, k + 1, icon_svg(ic, INK, c), INK, e, md(ttl), md(txt), c, VIO, md(eg)))
    return '<div style="display:flex;flex-direction:column;gap:3.5mm">%s</div>' % "".join(out)

def ladder():
    steps = [("المهمة فقط", "«خطّط لي رحلة عائلية ليومين». (عامة جداً — سيخمن الذكاء الاصطناعي كل شيء)."),
             ("+ الدور", "«تصرّف كخبير في تخطيط الرحلات العائلية. خطّط لي رحلة ليومين»."),
             ("+ السياق", "«... لعائلة مكونة من أب وأم وطفلين (أعمارهما 6 و10 سنوات)، نفضل الأماكن المفتوحة والحدائق والأنشطة الترفيهية الهادئة»."),
             ("+ القيود", "«... بميزانية متوسطة، مع تجنّب المشي لمسافات طويلة في وقت الظهيرة»."),
             ("+ النبرة", "«... اكتب الاقتراحات بأسلوب واضح وعملي ومباشر»."),
             ("+ صيغة المخرجات", "«... نظّم الخطة في جدول مقسّم إلى (صباحاً، ظهراً، مساءً) لكل يوم، مع نصيحة واحدة سريعة لتجهيز حقيبة الأطفال».")]
    rec("steps", items=[("الخطوة %d (%s)" % (i + 1, a), b) for i, (a, b) in enumerate(steps)])
    cols = [PINK, LIME, CYAN, AMBER, MINT, "#B79CFF"]
    out = []
    for i, (a, b_) in enumerate(steps):
        q = 20 + i * 16
        out.append('<div style="display:flex;align-items:stretch;gap:3mm">'
                   '<div style="flex:none;width:22mm;background:%s;border-radius:3.5mm;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font:900 7pt Cairo">الخطوة</div><div style="font:900 20pt/1 Cairo">%d</div></div>'
                   '<div style="flex:1;background:#fff;border:.4mm solid #E3DDF0;border-radius:3.5mm;padding:3mm 3.5mm"><div style="font:900 11pt Cairo;color:%s">%s</div><div style="font:500 10pt/1.7 Plex">%s</div></div>'
                   '<div style="flex:none;width:24mm;display:flex;flex-direction:column;justify-content:center;gap:1mm"><div style="height:3mm;border-radius:2mm;background:#E8E3F3;overflow:hidden"><div style="height:100%%;width:%d%%;background:%s"></div></div><div style="font:800 7pt Cairo;color:#8A84A3">الدقة %d%%</div></div></div>' % (
                       cols[i], i + 1, VIO, a, md(b_), q if i < 5 else 100, VIO if i < 5 else "#2EC27E", q if i < 5 else 100))
    return '<div style="display:flex;flex-direction:column;gap:3.4mm">%s</div>' % "".join(out)

def family_trip_scene():
    b = ['<rect width="800" height="260" rx="28" fill="#DFF7FF"/>', '<circle cx="680" cy="70" r="40" fill="#FFD447"/>',
         '<path d="M0,190 q200,-60 400,-10 q200,50 400,-20 v100 h-800z" fill="#9BE08A"/>']
    for x in [60, 140, 720]:
        b.append('<rect x="%d" y="110" width="14" height="80" fill="#8E6B4A"/><circle cx="%d" cy="100" r="40" fill="#5FBF6A"/>' % (x, x + 7))
    b.append(person(230, 40, .78, CORAL, SKIN, HAIR, "short"))
    b.append(person(320, 44, .76, VIO, SKIN, HAIR, "hijab"))
    b.append(person(410, 110, .5, AMBER, SKIN, HAIR, "short", "wave"))
    b.append(person(470, 96, .56, PINK, SKIN, "#5A3A22", "long"))
    b.append('<rect x="560" y="150" width="70" height="56" rx="10" fill="%s"/><rect x="580" y="140" width="30" height="14" rx="6" fill="none" stroke="%s" stroke-width="5"/>' % (CYAN, INK))
    b.append(t(595, 186, 18, "حقيبة", INK, 900))
    return svg(800, 260, "".join(b))

def pages():
    opener(2)
    reset()
    body = (KICK("الصيغة الذهبية") + H1("وصفة الأمر الناجح") +
            P("في الفصل الأول تعرّفنا على القاعدة الذهبية: الذكاء الاصطناعي مساعد شديد الذكاء، لكنه لا يقرأ أفكارك. والآن حان وقت السؤال العملي الأهم: **كيف أصوغ طلبي بوضوح دون أن أشعر بالحيرة أو أنسى تفصيلاً مهماً؟**", "lead") +
            P("الجواب يكمن في وصفة بسيطة تُعرف بـ ==«الصيغة الذهبية للأمر الناجح»==. تماماً مثل وصفة الطبخ، عندما تجمع المكونات الأساسية بالترتيب الصحيح، تحصل في كل مرة على نتيجة متقنة ومناسبة تماماً لما تريده.") +
            FIG(anatomy(), 92, "كل لون عنصر من العناصر الستة — والنتيجة أمر لا يحتاج إلى تخمين", alt="تشريح أمر احترافي ملوّن بالعناصر الستة") +
            '<div class="mt4"></div>' +
            FIG(svg(800, 230, "".join(['<rect width="800" height="230" rx="28" fill="%s"/>' % SKY] +
                ['<g transform="translate(%d,40)"><rect width="104" height="104" rx="28" fill="%s"/><g transform="translate(20,20)">%s</g></g>' % (30 + i * 125, c, icon(ic, INK, c)) for i, (ic, a, e, c) in enumerate(EL)] +
                [t(82 + i * 125, 180, 20, a, INK, 900) for i, (ic, a, e, c) in enumerate(EL)] +
                [t(82 + i * 125, 208, 14, e, "#6F6A88", 700, fam="Mono") for i, (ic, a, e, c) in enumerate(EL)])), 46, "العناصر الستة في لمحة — مثل مكونات وصفة الطبخ", alt="العناصر الستة"))
    add(2, body)

    reset()
    body = (KICK("العناصر الستة") + H2("العناصر الستة للأمر الاحترافي", 1) +
            P("يتكوّن الأمر المتكامل من ستة عناصر واضحة يمكنك استخدامها معاً أو اختيار ما يناسب طلبك منها:") + els_cards(range(0, 3)) + '<div class="mt4"></div>' + FIG(role_demo(), 64, "قوة «الدور»: السؤال نفسه… ثلاث إجابات مختلفة حسب الدور الذي تعطيه", alt="السؤال نفسه بثلاثة أدوار"))
    add(2, body)
    reset()
    body = (KICK("العناصر الستة") + els_cards(range(3, 6)) + '<div class="mt4"></div>' +
            CALL("ملاحظة مهمة للمبتدئين", "لستَ مضطراً لكتابة العناصر الستة في كل مرة! إذا كان سؤالك بسيطاً (مثل تحويل عملة أو معرفة معنى كلمة)، يكفي سطر واحد. أما في المهام التي تهمك وتريد منها نتيجة دقيقة، فكل عنصر تضيفه **يرفع جودة الإجابة خطوة إلى الأعلى**.", cls="ink", ic="bulb") + '<div class="mt4"></div>' + FIG(formats_demo(), 54, "قوة «صيغة المخرجات»: اطلب الشكل الذي يناسبك", alt="أشكال المخرجات"))
    add(2, body)

    reset()
    body = (KICK("تطبيق حي") + H2("بناء أول أمر احترافي خطوة بخطوة", 2) +
            P("لنتخيل أنك تريد تنظيم رحلة عائلية قصيرة ليومين، ولنرَ كيف نبني الأمر تدريجياً بإضافة عنصر واحد في كل خطوة:") +
            ladder() + '<div class="mt4"></div>' +
            PROMPT("تصرّف كخبير في تخطيط الرحلات العائلية. خطّط لي برنامج رحلة لمدة يومين لعائلة مكونة من أب وأم وطفلين (أعمارهما 6 و10 سنوات)، نفضل الأماكن المفتوحة والأنشطة الترفيهية الهادئة، وذلك بميزانية متوسطة ومع تجنّب المشي الطويل وقت الظهيرة. اكتب بأسلوب عملي ومباشر، ونظّم الخطة في جدول مقسّم إلى (صباحاً، ظهراً، مساءً) لكل يوم، وأضف في النهاية قائمة قصيرة بـ 5 أغراض أساسية لحقيبة الأطفال.", "strong", label="الأمر النهائي الجاهز للإرسال"))
    add(2, body)

    reset()
    trip = ('<h5>🧳 برنامج رحلة عائلية — يومان</h5><table><tr><th>اليوم</th><th>صباحاً</th><th>ظهراً</th><th>مساءً</th></tr>'
            '<tr><td>الأول</td><td>نزهة في حديقة كبيرة وفطور خفيف 🌳</td><td>غداء وراحة في مكان مظلل</td><td>جولة هادئة على الشاطئ أو البحيرة</td></tr>'
            '<tr><td>الثاني</td><td>مزرعة تعليمية للأطفال 🐑</td><td>نشاط داخلي: متحف أو مكتبة أطفال</td><td>عشاء عائلي ونزهة قصيرة</td></tr></table>'
            '<div style="margin-top:2mm"><b>🎒 5 أغراض أساسية لحقيبة الأطفال:</b> ماء ووجبات خفيفة · قبعة وواقي شمس · مناديل مبللة · ملابس احتياطية · لعبة صغيرة أو كتاب تلوين.</div>'
            '<div style="margin-top:1.4mm">💡 <b>نصيحة:</b> جهّزوا الحقيبة في الليلة السابقة لتجنّب التوتر صباحاً.</div>')
    body = (KICK("النتيجة") + H2("ماذا يعطيك هذا الأمر؟") +
            P("بعد إرسال الأمر النهائي، ستحصل على خطة جاهزة ومنظمة بدلاً من اقتراحات عامة متفرقة. هذا شكل تقريبي لما سيظهر لك:") +
            FIG(family_trip_scene(), 54, "عائلة من أربعة أفراد ورحلة هادئة مصممة على مقاسهم", alt="عائلة في رحلة") + '<div class="mt4"></div>' +
            RESULT("تصرّف كخبير في تخطيط الرحلات العائلية. خطّط لي برنامج رحلة لمدة يومين...", trip, None, "نتيجة تقريبية للأمر النهائي: جدول + قائمة الحقيبة", res="خطة جاهزة") +
            '<div class="grow"></div>' +
            ROW(*['<div style="background:%s;border-radius:4mm;padding:3mm;text-align:center;font:900 9.5pt Cairo">%s<div style="font:600 8pt Plex">%s</div></div>' % (c, a, b_) for a, b_, c in
                  [("✓ الدور", "خبير رحلات", LIME), ("✓ السياق", "عائلة + أعمار", CYAN), ("✓ القيود", "ميزانية + الظهيرة", AMBER), ("✓ الصيغة", "جدول + قائمة", "#B79CFF")]], gap=3))
    add(2, body)

    # examples 1 & 2
    reset()
    recipe = ('<h5>🍳 وصفتان في أقل من 15 دقيقة</h5><b>1) شكشوكة سريعة:</b><ol><li>اقلِ البصل حتى يذبل.</li><li>أضف الطماطم المقطعة 5 دقائق.</li><li>اكسر البيض فوقها وغطِّ 4 دقائق.</li><li>قدّمها مع الخبز المحمّص.</li></ol>'
              '<b>2) توست الجبن والطماطم:</b><ol><li>ضع الجبن الأبيض وشرائح الطماطم على الخبز.</li><li>حمّصه في المقلاة 3 دقائق.</li><li>أضف بيضة مقلية بجانبه.</li></ol>')
    story = ('<div style="display:flex;gap:3mm;align-items:flex-start"><div style="flex:none;width:26mm;height:30mm">%s</div><div><h5>💧 رحلة قطرة الماء الصغيرة</h5>'
             'كانت «قطرة» تعيش في البحر الأزرق. وفي يوم مشمس، دفّأتها الشمس فصارت خفيفة جداً وطارت إلى السماء! هناك التقت بصديقاتها القطرات، فتجمّعن معاً وصنعن غيمة بيضاء كبيرة. '
             'ومع الوقت صارت الغيمة ثقيلة، فقالت القطرات: «هيا نعود إلى الأرض!» ونزلن مطراً يسقي الأشجار والأزهار... ثم عادت «قطرة» إلى البحر لتبدأ رحلتها من جديد. 🌧️</div></div>') % svg(120, 140, drop_char())
    body = (KICK("خمسة أمثلة تطبيقية") + H2("أمثلة (قبل وبعد) من الحياة اليومية والدراسة والعمل", 3) +
            H3("المثال الأول: الحياة اليومية (الطبخ بالمكونات المتوفرة)") +
            ROW(PROMPT("أعطني وصفة عشاء.", "weak") +
                PROMPT("تصرّف كطاهٍ متخصص في الوجبات المنزلية السريعة. لديّ في المطبخ: بيض، طماطم، بصل، خبز، وجبن أبيض. اقترح لي وصفتين مختلفتين لعشاء خفيف ولذيذ يمكن تحضيره في أقل من 15 دقيقة دون الحاجة لشراء أي مكونات إضافية. اعرض كل وصفة في خطوات مرقّمة وقصيرة بلغة بسيطة جداً.", "strong"),
                RESULT(None, recipe, None, "نتيجة تقريبية: وصفتان بخطوات مرقّمة", res="وصفات"), ratio=[1, 1], gap=5) +
            H3("المثال الثاني: الحياة الأسرية (شرح فكرة لطفل)") +
            ROW(PROMPT("كيف تتكون الأمطار؟", "weak") +
                PROMPT("تصرّف كراوي قصص تربوي. اشرح كيف تتكون الأمطار لطفل عمره 7 سنوات على شكل قصة قصيرة ممتعة بطلتها \"قطرة ماء صغيرة\"، بلغة عربية سهلة ودافئة، وفي حدود 150 كلمة فقط، دون استخدام مصطلحات علمية معقدة.", "strong"),
                RESULT(None, story, None, "نتيجة تقريبية: قصة دافئة بدلاً من شرح علمي جاف", res="قصة"), ratio=[1, 1], gap=5))
    add(2, body)

    reset()
    quiz = ('<h5>📚 ملخص: الطاقة المتجددة</h5><ol><li>طاقة تأتي من مصادر لا تنفد: الشمس، الرياح، الماء.</li><li>نظيفة ولا تلوّث الهواء تقريباً.</li><li>الألواح الشمسية تحوّل ضوء الشمس إلى كهرباء.</li><li>توربينات الرياح تحوّل حركة الهواء إلى طاقة.</li><li>تقلل اعتمادنا على النفط والفحم.</li></ol>'
            '<b>اختبر نفسك:</b><table><tr><th>السؤال</th><th>الإجابة</th></tr><tr><td>الفحم طاقة متجددة.</td><td>✗ خطأ</td></tr><tr><td>الرياح مصدر للطاقة النظيفة.</td><td>✓ صح</td></tr><tr><td>الألواح الشمسية تنتج كهرباء.</td><td>✓ صح</td></tr></table>')
    mail = ('<div style="background:#fff;border-radius:2mm;padding:2mm 3mm;border:.3mm solid #E3DDF0">'
            '<div style="font:800 8pt Cairo;color:#8A84A3">الموضوع:</div><div style="font:900 9pt Cairo;margin-bottom:1.5mm">طلب تأجيل اجتماع الغد إلى يوم الخميس</div>'
            'مرحباً أ. سامي،<br>أعتذر عن عدم قدرتي على حضور اجتماع الغد الساعة 10 صباحاً بسبب ظرف طارئ. هل يمكننا تأجيله إلى يوم الخميس في التوقيت نفسه؟<br>شكراً لتفهّمك، وأتطلع للقائك.<br>مع التحية،<br>[اسمك]</div>')
    body = (H3("المثال الثالث: الدراسة والتعلّم الذاتي") +
            ROW(PROMPT("لخّص لي درس الطاقة المتجددة.", "weak") +
                PROMPT("تصرّف كمعلم علوم متميز في تبسيط الدروس. سألصق لك أدناه نص درس عن الطاقة المتجددة؛ لخّصه لي في 5 نقاط رئيسية سهلة الحفظ لطالب في المرحلة الثانوية، ثم ضع لي 3 أسئلة قصيرة (صح أو خطأ) مع إجاباتها الصحيحة لأختبر فهمي بنفسي.", "strong"),
                RESULT(None, quiz, None, "نتيجة تقريبية: ملخص + اختبار ذاتي", res="ملخص"), gap=5) +
            H3("المثال الرابع: العمل والتواصل المهني") +
            ROW(PROMPT("اكتب إيميل اعتذار عن موعد.", "weak") +
                PROMPT("تصرّف كخبير تواصل مهني. اكتب رسالة بريد إلكتروني قصيرة ومهذبة لزميلي في العمل أعتذر فيها عن عدم قدرتي على حضور اجتماع الغد الساعة 10 صباحاً بسبب ظرف طارئ، وأقترح تأجيله إلى يوم الخميس في التوقيت نفسه. اجعل النبرة رسمية وودية في آنٍ واحد، وألا تتجاوز الرسالة 80 كلمة، مع اقتراح عنوان مناسب للرسالة.", "strong"),
                RESULT(None, mail, None, "نتيجة تقريبية: رسالة جاهزة للإرسال (أقل من 80 كلمة)", res="بريد"), gap=5) + '<div class="grow"></div>' + FIG(study_mail_strip(), 34, "من مدخلات فوضوية إلى مخرجات جاهزة للاستخدام", alt="تحويل المهام"))
    add(2, body)

    reset()
    budget = ('<h5>💰 خطة بسيطة لراتب 1000 دولار</h5><div style="display:flex;gap:3mm;align-items:center"><div style="flex:none;width:34mm;height:34mm">%s</div>'
              '<ol><li><b>ادفع لنفسك أولاً:</b> حوّل 200$ للادخار يوم استلام الراتب.</li><li><b>الأساسيات:</b> 500$ للسكن والفواتير والطعام.</li>'
              '<li><b>مصروف يومي محدد:</b> 200$ للقهوة والمشتريات الصغيرة (≈ 50$ أسبوعياً).</li><li><b>الطوارئ والأهداف:</b> 100$ لصندوق الطوارئ.</li></ol></div>'
              '💡 جرّب قاعدة «انتظر 24 ساعة» قبل أي شراء عشوائي.') % donut([(50, VIO, "500"), (20, LIME, "200"), (20, PINK, "200"), (10, AMBER, "100")])
    body = (H3("المثال الخامس: تنظيم المصاريف الشخصية") +
            PROMPT("كيف أوفّر من راتبي؟", "weak") +
            PROMPT("تصرّف كمستشار مالي مبسّط للأفراد. دخلي الشهري ثابت وأشعر أن معظم المال يضيع في المصاريف اليومية الصغيرة مثل القهوة والمشتريات العشوائية. صمّم لي خطة بسيطة لتقسيم الدخل الشهري تناسب شخصاً مبتدئاً لا يحب الجداول المحاسبية المعقدة. اعرض الخطة في 4 خطوات عملية قابلة للتطبيق من الشهر القادم، مع مثال رقمي مبسّط على راتب قدره 1000 دولار.", "strong") +
            RESULT(None, budget, None, "نتيجة تقريبية: خطة من 4 خطوات مع مثال رقمي", res="خطة مالية") +
            '<div class="grow"></div>' +
            FIG(svg(800, 200, '<rect width="800" height="200" rx="28" fill="%s"/>' % LIME + "".join(
                '<rect x="%d" y="%d" width="120" height="%d" rx="14" fill="%s"/>' % (60 + i * 150, 170 - hh, hh, c) + t(120 + i * 150, 160 - hh, 22, v, INK, 900, fam="Mono")
                for i, (hh, c, v) in enumerate([(120, VIO, "500$"), (60, WHITE, "200$"), (60, PINK, "200$"), (30, AMBER, "100$")])) +
                bot(660, 40, .75, INK, INK, LIME, "happy", arms=False)), 40, "تقسيم الراتب بصرياً: أساسيات · ادخار · مصروف يومي · طوارئ", alt="مخطط تقسيم الراتب"))
    add(2, body)

    reset()
    blanks = [("الدور", "تصرّف كأنك..."), ("السياق", "وضعي الحالي هو..."), ("المهمة", "أريد منك أن..."),
              ("القيود", "بشرط أن... وتجنّب..."), ("النبرة والجمهور", "بأسلوب... يناسب..."), ("صيغة المخرجات", "اعرض النتيجة على شكل...")]
    sheet = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">%s</div>' % "".join(
        '<div style="background:#fff;border:.4mm solid #E3DDF0;border-radius:4mm;padding:2.5mm 3mm"><div style="display:flex;align-items:center;gap:2mm;font:900 10pt Cairo"><span style="width:7mm;height:7mm">%s</span>%s</div>'
        '<div style="font:600 9pt Plex;color:#6F6A88;margin-top:1mm">%s</div><div style="border-bottom:.4mm dashed #CFC8E3;height:7mm"></div><div style="border-bottom:.4mm dashed #CFC8E3;height:7mm"></div></div>' % (
            icon_svg(EL[i][0], INK, EL[i][3], tile=EL[i][3]), a, b_) for i, (a, b_) in enumerate(blanks))
    body = (EX("تمرين الفصل الثاني", ["اختر مهمة حقيقية تحتاجها اليوم (مثلاً: كتابة رسالة مهمة، تنظيم عطلة نهاية الأسبوع، تعلّم مهارة جديدة، أو تجهيز قائمة تسوق).",
                                      "املأ الفراغات الستة التالية في ذهنك أو على ورقة: الدور (تصرّف كأنك...)، السياق (وضعي الحالي هو...)، المهمة (أريد منك أن...)، القيود (بشرط أن... وتجنّب...)، النبرة والجمهور (بأسلوب... يناسب...)، وصيغة المخرجات (اعرض النتيجة على شكل...).",
                                      "اجمع هذه الجمل في رسالة واحدة وأرسلها لأداة الذكاء الاصطناعي التي تستخدمها.",
                                      "تأمّل النتيجة: هل شعرت بأن الإجابة أصبحت أقرب بكثير لما كنت تتخيله؟"],
               intro="حان دورك لتجربة الصيغة الذهبية بنفسك خلال **5 دقائق فقط**:") + '<div class="mt4"></div>' +
            FIG('<div style="padding:4mm;background:%s;height:100%%"><div style="font:900 11pt Cairo;margin-bottom:2.5mm">✎ ورقة عمل: املأ الفراغات الستة</div>%s</div>' % (SKY, sheet), None, "ورقة عمل قابلة للطباعة — املأها ثم اجمعها في أمر واحد", alt="ورقة عمل العناصر الستة") +
            '<div class="grow"></div>' +
            SUM("خلاصة الفصل الثاني", ["الأمر الناجح يرتكز على ستة عناصر بسيطة: **الدور، السياق، المهمة، القيود، النبرة والجمهور، وصيغة المخرجات**.",
                                       "تحديد صيغة المخرجات (جدول، نقاط، خطوات) يوفّر عليك وقت القراءة ويعطيك نتيجة جاهزة للاستخدام الفوري.",
                                       "لا تحفظ العناصر كقالب جامد؛ بل استخدمها كقائمة فحص سريعة تختار منها ما يوضّح طلبك ويجعل الذكاء الاصطناعي يفهمك من المرة الأولى."]))
    add(2, body)

def drop_char():
    return ('<path d="M60,10 q40,55 40,85 a40,40 0 0 1 -80,0 q0,-30 40,-85z" fill="%s"/>' % CYAN +
            '<path d="M42,70 q-6,14 2,26" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
            '<circle cx="50" cy="98" r="5" fill="%s"/><circle cx="72" cy="98" r="5" fill="%s"/><path d="M52,112 q9,8 18,0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (INK, INK, INK) +
            '<circle cx="44" cy="108" r="5" fill="%s" opacity=".5"/><circle cx="80" cy="108" r="5" fill="%s" opacity=".5"/>' % (PINK, PINK))

def donut(parts):
    out = []; a0 = -90
    for pct, c, lab in parts:
        a1 = a0 + 360 * pct / 100.0
        r = 46; cx = cy = 60
        x0 = cx + r * math.cos(math.radians(a0)); y0 = cy + r * math.sin(math.radians(a0))
        x1 = cx + r * math.cos(math.radians(a1)); y1 = cy + r * math.sin(math.radians(a1))
        out.append('<path d="M%.1f,%.1f A%d,%d 0 %d 1 %.1f,%.1f" stroke="%s" stroke-width="24" fill="none"/>' % (x0, y0, r, r, 1 if pct > 50 else 0, x1, y1, c))
        am = math.radians((a0 + a1) / 2)
        out.append(t(cx + r * math.cos(am), cy + r * math.sin(am) + 4, 10, lab, INK if c != VIO else WHITE, 800, fam="Mono"))
        a0 = a1
    out.append(t(60, 66, 15, "1000$", INK, 900, fam="Mono"))
    return svg(120, 120, "".join(out))
