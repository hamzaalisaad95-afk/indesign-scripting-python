# -*- coding: utf-8 -*-
from book import *

def mini(kind, c, ic):
    """small 'result' thumbnail 200x200"""
    b = ['<rect width="200" height="200" rx="26" fill="%s"/>' % c, '<rect x="16" y="16" width="168" height="168" rx="16" fill="#fff"/>']
    if kind == "bul":
        for i in range(4):
            b.append('<circle cx="160" cy="%d" r="7" fill="%s"/>' % (52 + i * 32, INK) + lines(34, 48 + i * 32, 110, 1, 0, "#CFC8E3", 9, .9 - i * .1))
    elif kind == "table":
        for r in range(4):
            for k in range(3):
                b.append('<rect x="%d" y="%d" width="46" height="26" rx="4" fill="%s"/>' % (30 + k * 50, 40 + r * 32, INK if r == 0 else ("#EFE9FF" if (r + k) % 2 else "#fff")))
        b.append('<rect x="28" y="38" width="152" height="128" rx="6" fill="none" stroke="%s" stroke-width="2"/>' % INK)
    elif kind == "chat":
        b.append(bubble(70, 36, 100, 34, INK, "right", 12) + bubble(30, 86, 110, 34, "#EFE9FF", "left", 12) + bubble(70, 136, 100, 30, INK, "right", 12))
    elif kind == "plan":
        for i in range(14):
            b.append('<rect x="%d" y="%d" width="30" height="30" rx="6" fill="%s"/>' % (148 - (i % 4) * 38, 40 + (i // 4) * 36, c if i < 5 else "#EFE9FF"))
    elif kind == "quiz":
        b.append(t(100, 90, 60, "؟", INK, 900))
        for i, ok in enumerate(["✓", "✗"]):
            b.append('<rect x="40" y="%d" width="120" height="28" rx="14" fill="%s"/>' % (110 + i * 36, LIME if i == 0 else "#FFE2DE") + t(100, 130 + i * 36, 18, ok, INK, 900))
    elif kind == "mail":
        b.append('<rect x="32" y="50" width="136" height="100" rx="10" fill="%s"/><path d="M34,54 l66,50 l66,-50" stroke="#fff" stroke-width="6" fill="none"/>' % INK)
    elif kind == "story":
        b.append('<path d="M30,60 q35,-14 70,0 q35,-14 70,0 v100 q-35,-14 -70,0 q-35,-14 -70,0z" fill="%s"/><path d="M100,60 v100" stroke="#fff" stroke-width="4"/>' % INK)
        b.append(sparkle(140, 40, 14, c))
    elif kind == "ideas":
        for i in range(5):
            b.append('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (50 + (i * 47) % 110, 55 + (i * 29) % 100, 16 + i * 3, [INK, c, "#EFE9FF", INK, c][i]))
    elif kind == "chart":
        for i, hh in enumerate([60, 100, 80, 130]):
            b.append('<rect x="%d" y="%d" width="28" height="%d" rx="6" fill="%s"/>' % (36 + i * 34, 170 - hh, hh, INK if i % 2 else c))
    elif kind == "check":
        for i in range(4):
            b.append('<rect x="146" y="%d" width="22" height="22" rx="5" fill="%s"/>' % (40 + i * 34, LIME) + '<path d="M150,%d l6,6 l9,-11" stroke="%s" stroke-width="4" fill="none"/>' % (52 + i * 34, INK) + lines(34, 48 + i * 34, 100, 1, 0, "#CFC8E3", 9))
    elif kind == "steps":
        for i in range(5):
            b.append('<rect x="%d" y="%d" width="%d" height="22" rx="6" fill="%s"/>' % (30 + i * 12, 40 + i * 28, 140 - i * 12, [INK, c, INK, c, LIME][i]))
    elif kind == "text":
        b.append(lines(30, 44, 140, 6, 20, "#CFC8E3", 9, .5))
        b.append('<rect x="30" y="60" width="80" height="10" rx="5" fill="%s"/>' % c)
    b.append('<g transform="translate(130,130) scale(.85)"><circle cx="32" cy="32" r="36" fill="%s"/>%s</g>' % (INK, icon(ic, c, INK)))
    return svg(200, 200, "".join(b))

LIB = [
    ("أولاً: أوامر التعلّم والفهم", "book", CYAN, [
        ("شرح مفهوم صعب ببساطة شديدة", "اشرح لي مفهوم [اسم الموضوع] بلغة عربية سهلة جداً وكأنك تشرحه لشخص مبتدئ تماماً، باستخدام تشبيه من الحياة اليومية، وفي حدود 150 كلمة فقط.", "text", "bulb"),
        ("تلخيص نص طويل في نقاط عملية", "لخّص النص التالي في 5 نقاط رئيسية واضحة ومباشرة، ثم اذكر لي فائدة عملية واحدة يمكنني تطبيقها فوراً. اعتمد على النص فقط: [ألصق النص هنا].", "bul", "list"),
        ("خطة تعلّم مهارة جديدة", "أريد تعلّم أساسيات [اسم المهارة] من الصفر، وأملك [عدد الدقائق] دقيقة يومياً. صمّم لي خطة بسيطة لمدة أسبوعين مقسّمة إلى دروس قصيرة وتطبيقات يومية.", "plan", "cal"),
        ("اختبار الفهم الذاتي", "أدرس موضوع [اسم الموضوع]. اطرح عليّ 5 أسئلة تدريجية واحداً تلو الآخر لاختبار فهمي، ولا تعطني الإجابة الصحيحة إلا بعد أن أردّ بنفسي.", "quiz", "q"),
        ("التدريب على محادثة بلغة أجنبية", "تصرّف كمعلم لغة [إنجليزية / فرنسية / ...] صبور. مستواي [مبتدئ / متوسط]. ابدأ معي محادثة قصيرة حول [موقف يومي]، وصحّح لي أخطائي بلطف بعد كل رد.", "chat", "chat"),
        ("المقارنة بين فكرتين أو مفهومين", "قارن بين [المفهوم الأول] و[المفهوم الثاني] في جدول بسيط يوضح: التعريف، وأهم الفروقات، ومتى نستخدم كل منهما، بأسلوب سهل ومختصر.", "table", "layout"),
        ("معرفة أهم أسئلة أي مجال", "أريد أن أفهم مجال [اسم المجال] بسرعة. ما أهم 7 أسئلة يطرحها المبتدئون في هذا المجال؟ أجب عن كل سؤال في سطرين فقط.", "bul", "q")]),
    ("ثانياً: أوامر العمل والإنتاجية", "brief", AMBER, [
        ("ترتيب قائمة مهام مزدحمة", "لديّ المهام التالية اليوم: [اذكر المهام]. وقتي المتاح من [الساعة] إلى [الساعة]. رتّبها لي حسب الأولوية في جدول واقعي مع فترات راحة قصيرة.", "table", "clock"),
        ("تحويل ملاحظات عشوائية إلى ملخص اجتماع", "حوّل الملاحظات التالية إلى ملخص اجتماع منظم يتضمن: أهم القرارات، المهام المطلوبة، والمواعيد النهائية، دون إضافة معلومات من عندك: [ألصق الملاحظات].", "bul", "doc"),
        ("الاستعداد لمقابلة عمل", "تصرّف كمسؤول توظيف. لديّ مقابلة لوظيفة [اسم الوظيفة]. اطرح عليّ 5 أسئلة متوقعة واحداً تلو الآخر، وبعد كل إجابة مني قدّم لي ملاحظة سريعة لتحسين ردي.", "chat", "brief"),
        ("تطوير نقاط السيرة الذاتية", "أعد صياغة خبرتي التالية لتصبح 4 نقاط احترافية واضحة وقوية تناسب السيرة الذاتية لوظيفة [اسم الوظيفة]: [اكتب مهامك ببساطة].", "check", "id"),
        ("التفاوض المهذب أو طلب ترقية/إجازة", "ساعدني في صياغة حديث مهني هادئ ومقنع أطلب فيه من مديري [إجازة / تعديل دوام / زيادة مسؤوليات]. أعطني 3 نقاط رئيسية أركّز عليها بأسلوب واثق ومهذب.", "bul", "mega"),
        ("تقسيم مشروع كبير إلى خطوات صغيرة", "لديّ مشروع [اذكر المشروع] وأشعر بالارتباك من حجمه. قسّمه لي إلى 5 مراحل صغيرة وواضحة، وأخبرني بأبسط خطوة يمكنني إنجازها خلال 15 دقيقة فقط لأبدأ.", "steps", "flag"),
        ("تحسين عرض تقديمي (Presentation)", "أعدّ عرضاً تقديمياً مدته [عدد الدقائق] دقائق حول [الموضوع] لجمهور من [نوع الجمهور]. اقترح لي هيكلاً من [عدد الشرائح] شرائح مع عنوان ونقطتين لكل شريحة.", "chart", "layout")]),
    ("ثالثاً: أوامر الكتابة والتواصل", "pen", PINK, [
        ("كتابة رسالة بريد إلكتروني مهذبة", "اكتب رسالة بريد إلكتروني قصيرة ومهذبة إلى [الجهة أو الشخص] بخصوص [الموضوع]، بنبرة [رسمية / ودية]، في حدود 90 كلمة، مع اقتراح عنوان واضح للرسالة.", "mail", "mail"),
        ("تدقيق نص وتحسين أسلوبه", "راجع النص التالي لغوياً وإملائياً، واجعله أكثر سلاسة ووضوحاً مع الحفاظ على معناه الأصلي وأسلوبي البسيط، ثم اذكر لي أهم التعديلات التي أجريتها: [ألصق النص].", "text", "check"),
        ("اختصار نص طويل دون فقدان المعنى", "اختصر النص التالي إلى نصف طوله تقريباً مع الإبقاء على الأفكار الجوهرية فقط، وبأسلوب مباشر وسهل القراءة: [ألصق النص].", "text", "doc"),
        ("تغيير نبرة رسالة قبل إرسالها", "كتبتُ هذه الرسالة وأشعر أنها تبدو [حادة / رسمية أكثر من اللازم]. أعد صياغتها لتكون أكثر هدوءاً ولطفاً واحترافية دون أن تفقد وضوحها: [ألصق الرسالة].", "chat", "heart"),
        ("كتابة منشور لمنصات التواصل الاجتماعي", "اكتب منشوراً قصيراً وجذاباً لمنصة [فيسبوك / إنستغرام / لينكدإن] حول [الفكرة أو النصيحة]، بأسلوب قريب من الناس، وينتهي بسؤال خفيف يشجّع على التفاعل.", "text", "phone"),
        ("صياغة رسالة اعتذار أو شكر دافئة", "اكتب لي رسالة [شكر / اعتذار] قصيرة ودافئة ومباشرة إلى [صديق / زميل / جار] بمناسبة [اذكر الموقف]، في 4 أسطر فقط، بعيداً عن المبالغة والكلام المكرر.", "mail", "heart"),
        ("كتابة وصف واضح لمنتج أو خدمة", "اكتب وصفاً صادقاً وجذاباً لمنتج [اسم المنتج] يبرز أهم 3 فوائد عملية للمشتري، بلغة بسيطة ومقنعة، وفي حدود 80 كلمة.", "check", "box")]),
    ("رابعاً: أوامر التفكير الإبداعي وحل المشكلات", "bulb", "#B79CFF", [
        ("العصف الذهني وتوليد الأفكار", "أحتاج إلى 10 أفكار عملية ومختلفة لـ [موضوع أو مشروع أو هدية] بميزانية [محدودة / متوسطة]. قسّم الأفكار إلى: أفكار تقليدية مضمونة، وأفكار مبتكرة غير مألوفة.", "ideas", "bulb"),
        ("المقارنة واتخاذ القرار (التفكير خطوة بخطوة)", "أحتار بين خيارين: [الخيار الأول] و[الخيار الثاني]. فكّر خطوة بخطوة: اذكر مميزات وعيوب كل خيار، ثم أخبرني ما السؤال الأهم الذي يجب أن أسأله لنفسي قبل أن أقرر.", "table", "brain"),
        ("اكتشاف نقاط الضعف في فكرة ما", "لديّ فكرة وهي [اشرح فكرتك]. تصرّف كمستشار صريح وودود، واذكر لي 3 تحديات أو مشكلات قد تواجهني عند تطبيقها، مع حل عملي مقترح لكل تحدٍ.", "bul", "warn"),
        ("تبسيط مشكلة معقدة", "أواجه مشكلة [اشرح المشكلة باختصار]. ساعدني على تفكيكها إلى أسبابها الأساسية، واقترح لي 3 حلول عملية بسيطة يمكنني تجربة أحدها هذا الأسبوع.", "steps", "target"),
        ("تقنية «اسألني قبل أن تجيب» للمشاريع الجديدة", "أريد أن أبدأ [اذكر هدفك أو مشروعك]. لا تعطني الخطة الآن؛ اسألني أولاً 5 أسئلة قصيرة لتفهم ظروفي وميزانيتي وهدفي، ثم اقترح لي الخطة الأنسب.", "chat", "q"),
        ("اقتراح أسماء وعناوين جذابة", "اقترح لي 8 أسماء أو عناوين عربية قصيرة وسهلة التذكر لـ [مشروع / قناة / مقال / مبادرة] تدور فكرته حول [الموضوع]، مع شرح بسيط لفكرة كل اسم.", "ideas", "star"),
        ("توليد أفكار هدايا شخصية", "أبحث عن هدية لـ [العلاقة، مثل: والدتي / صديقي] عمره [العمر] ويحب [الهوايات]. ميزانيتي [المبلغ]. اقترح لي 5 أفكار هدايا عملية وذات طابع شخصي لطيف.", "ideas", "gift")]),
    ("خامساً: أوامر الحياة اليومية والأسرة", "home", MINT, [
        ("اقتراح وجبات بالمكونات المتوفرة في المطبخ", "لديّ في المطبخ المكونات التالية: [اذكر المكونات]. اقترح لي وصفتين لذيذتين وسريعتين يمكن تحضيرهما في أقل من [عدد الدقائق] دقيقة بخطوات مرقّمة وبسيطة.", "steps", "food"),
        ("تنظيم ميزانية شهرية بسيطة", "دخلي الشهري [المبلغ] وأريد تنظيم مصاريفي الأساسية والادخار دون تعقيد. صمّم لي تقسيماً بسيطاً للميزانية في جدول واضح، مع 3 نصائح عملية لتقليل المصاريف اليومية.", "chart", "card"),
        ("تخطيط رحلة أو نزهة عائلية", "خطّط لي برنامج نزهة أو رحلة لمدة [عدد الأيام] إلى [المكان أو المدينة] لعائلة مكونة من [عدد الأفراد وأعمارهم] بميزانية [متوسطة / اقتصادية]. اعرض البرنامج في جدول (صباحاً، ظهراً، مساءً).", "table", "plane"),
        ("قصة قصيرة هادفة قبل النوم للأطفال", "تصرّف كراوي قصص تربوي. اكتب قصة قصيرة وممتعة قبل النوم لطفل عمره [العمر] سنوات تغرس قيمة [الصدق / التعاون / الشجاعة]، بطلها [اسم الشخصية]، بلغة دافئة وبسيطة في 200 كلمة.", "story", "moon"),
        ("بناء عادة صحية يومية", "أريد بناء عادة [المشي / شرب الماء / القراءة / النوم المبكر] لكني أتوقف دائماً بعد بضعة أيام. صمّم لي خطة تدريجية سهلة جداً للأسابيع الثلاثة الأولى بحيث لا أشعر بالضغط.", "plan", "heart"),
        ("أفكار أنشطة منزلية بدون شاشات", "اقترح لي 6 أنشطة ممتعة وبسيطة يمكن ممارستها في المنزل مع [الأطفال / العائلة / الأصدقاء] لمدة ساعة دون استخدام الهواتف أو الشاشات، وبأدوات متوفرة في كل بيت.", "ideas", "people"),
        ("قائمة تجهيز سفر أو مناسبة", "أستعد لـ [السفر لمدة X أيام / استقبال ضيوف / الانتقال لمنزل جديد]. أعدّ لي قائمة فحص منظّمة ومقسّمة إلى فئات حتى لا أنسى أي غرض مهم.", "check", "box")]),
]

def lib_page(ci, start_no):
    reset()
    title, ic, c, items = LIB[ci]
    cards = []
    for k, (ttl, pr, kind, mic) in enumerate(items):
        n = start_no + k
        rec("prompt", text=pr, label="%d. %s" % (n, ttl), pkind="acc", note=None)
        rec("fig", id=None, svg=mini(kind, c, mic), cap=None, h=22, alt=ttl)
        cards.append('<div style="display:flex;gap:3.5mm;align-items:stretch;background:#fff;border-radius:4.5mm;border:.4mm solid #E3DDF0;padding:3.4mm 3.4mm">'
                     '<div style="flex:none;width:12mm;display:flex;flex-direction:column;align-items:center;gap:1mm"><div style="width:11mm;height:11mm;border-radius:3mm;background:%s;display:grid;place-items:center;font:900 12pt Cairo">%d</div></div>'
                     '<div style="flex:1"><div style="font:900 10.6pt/1.35 Cairo;margin-bottom:.8mm">%s</div><div style="font:500 9.8pt/1.75 Plex;color:#2B2547">«%s»</div></div>'
                     '<div style="flex:none;width:23mm;height:23mm;align-self:center">%s</div></div>' % (c, n, esc(ttl), ph(md(pr)), mini(kind, c, mic)))
    body = ('<div style="display:flex;align-items:center;gap:4mm;margin-bottom:3.5mm;background:%s;border-radius:5mm;padding:3mm 4mm">'
            '<span style="width:14mm;height:14mm">%s</span><div style="flex:1"><div style="font:800 8.5pt Cairo">مكتبة الأوامر الجاهزة · %d قوالب</div><div style="font:900 16pt/1.25 Cairo">%s</div></div>'
            '<div style="font:900 22pt Mono;direction:ltr">%02d–%02d</div></div>' % (c, icon_svg(ic, INK, c), len(items), title, start_no, start_no + len(items) - 1) +
            '<div style="display:flex;flex-direction:column;gap:2.6mm">%s</div>' % "".join(cards))
    rec("h2", text=title)
    # move heading before items in doc
    import kit as _k
    d = _k.DOC; d.insert(0, d.pop())
    add(7, body)

def pages():
    opener(7)
    reset()
    cats = "".join('<div style="background:%s;border-radius:5mm;padding:4mm;display:flex;align-items:center;gap:3mm"><span style="width:14mm;height:14mm;flex:none">%s</span>'
                   '<div><div style="font:900 11.5pt/1.3 Cairo">%s</div><div style="font:700 8.5pt Cairo">7 قوالب · من %d إلى %d</div></div></div>' % (c, icon_svg(ic, INK, c), t_.split(": ")[1], i * 7 + 1, i * 7 + 7)
                   for i, (t_, ic, c, _) in enumerate(LIB))
    howto = [("انسخ القالب", "اختر القالب المناسب لمهمتك.", "doc"), ("استبدل [...]", "ضع تفاصيلك الخاصة مكان ما بين القوسين.", "pen"), ("أرسل واستمتع", "ثم حسّن النتيجة بجولة حوار قصيرة.", "rocket")]
    body = (KICK("35 قالباً") + H1("مكتبتك الشخصية من الأوامر") +
            P("جمعنا لك في هذا الفصل مكتبة عملية تضم **35 قالباً جاهزاً للنسخ والتعديل** تغطي خمسة مجالات رئيسية في حياتك: التعلّم، والعمل، والكتابة، والتفكير الإبداعي، والحياة اليومية. كل ما عليك فعله هو نسخ القالب، واستبدال ما بين القوسين [...] بتفاصيلك الخاصة، ثم الاستمتاع بالنتيجة.", "lead") +
            H2("مكتبة الأوامر الجاهزة (35 قالباً للنسخ والتعديل)", 1) + REC("bul", items=[t_ for t_, _, _, _ in LIB]) +
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3.5mm">%s<div style="background:%s;border-radius:5mm;display:grid;place-items:center;color:%s;font:900 30pt Cairo">35 <span style="font-size:11pt">قالباً</span></div></div>' % (cats, INK, LIME) +
            '<div class="mt6"></div>' + H3("كيف تستخدم المكتبة؟ ثلاث خطوات فقط") +
            STEPS([(a, b_) for a, b_, _ in howto], cols=3, ics=[i for _, _, i in howto]) +
            '<div class="mt4"></div>' +
            PROMPT("اشرح لي مفهوم [اسم الموضوع] بلغة عربية سهلة جداً...", "acc", label="مثال: هكذا تبدو القوالب — الأجزاء الملوّنة هي ما تستبدله") +
            '<div class="grow"></div>' +
            FIG(svg(800, 220, '<rect width="800" height="220" rx="28" fill="%s"/>' % LIME + "".join(
                '<g transform="translate(%d,%d) rotate(%d)"><rect width="120" height="150" rx="14" fill="%s"/>%s</g>' % (40 + i * 105, 40 + (i % 2) * 10, (i % 3) * 4 - 4, c, lines(15, 30, 90, 4, 22, INK, 8, .5))
                for i, c in enumerate([CYAN, AMBER, PINK, "#B79CFF", MINT, WHITE, INK])) + bot(660, 50, .85, VIO, INK, LIME, "happy")), 44, None, alt="بطاقات القوالب"))
    add(7, body)
    n = 1
    for ci in range(5):
        lib_page(ci, n); n += 7

    reset()
    chk = [("هل المهمة واضحة؟", "استخدمتَ فعلاً محدداً مثل: لخّص، قارن، صمّم، اكتب."),
           ("هل أضفتُ السياق الكافي؟", "مستواي، هدفي، أو ظروفي الفعلية."),
           ("هل حدّدتُ الشكل والطول؟", "جدول، 5 نقاط، 100 كلمة، أسلوب بسيط."),
           ("هل راعيتُ الخصوصية؟", "تأكدتُ من عدم كتابة كلمات مرور، أرقام بنكية، أو بيانات هوية."),
           ("هل أنا مستعد للتحقق؟", "سأراجع أي أرقام أو حقائق حساسة من مصدر موثوق.")]
    CHK_REC = dict(title="راجع هذه النقاط الخمس خلال 5 ثوانٍ قبل الضغط على زر الإرسال", items=["☐ **%s** (%s)" % (a, b_) for a, b_ in chk], cls="ink", text=None)
    chk_html = "".join('<div style="display:flex;gap:3.5mm;align-items:center;padding:1.8mm 0;border-top:.3mm solid rgba(255,255,255,.15)">'
                       '<span style="flex:none;width:9mm;height:9mm;border-radius:2.5mm;border:.8mm solid %s;display:grid;place-items:center;font:900 12pt Cairo;color:%s">✓</span>'
                       '<div><div style="font:900 11.5pt Cairo">%s</div><div style="font:500 9.4pt Plex;color:#D9D3F2">%s</div></div></div>' % (LIME, LIME, a, b_) for a, b_ in chk)
    road = [("قاعدة الاستخدام اليومي (5 دقائق يومياً)", "اختر مهمة واحدة حقيقية كل يوم واستعن فيها بالذكاء الاصطناعي. الممارسة اليومية القصيرة تُكسبك الخبرة أسرع من قراءة عشرات الكتب.", "clock", CYAN),
            ("أنشئ «مذكّرة أوامرك الخاصة»", "افتح ملاحظة على هاتفك باسم «أوامري المفضلة»، واحفظ فيها كل أمر أعطاك نتيجة رائعة لتعيد استخدامه لاحقاً.", "phone", PINK),
            ("لا تتوقف عند الإجابة الأولى", "درّب نفسك دائماً على جملة التعديل: «اختصرها أكثر»، «أعطني مثالاً»، «اجعلها أبسط».", "loop", AMBER),
            ("ابقَ أنت القائد، والذكاء الاصطناعي هو المساعد", "الأدوات تتطور باستمرار، لكن المهارة التي ستبقى معك دائماً هي وضوح التفكير، وحسن السؤال، والقدرة على التمييز والمراجعة.", "flag", LIME)]
    road_svg = svg(800, 330, '<rect width="800" height="330" rx="28" fill="%s"/>' % SKY +
                   '<path d="M740,270 C600,270 620,90 470,110 S300,280 180,200 S90,70 60,60" stroke="%s" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="2 26"/>' % VIO +
                   "".join('<g transform="translate(%d,%d)"><circle r="44" fill="%s"/><g transform="translate(-26,-26) scale(.8)">%s</g><circle cx="32" cy="-32" r="15" fill="%s"/>%s</g>' % (
                       x, y, c, icon(ic, INK, c), INK, t(32, -26, 16, str(i + 1), LIME, 900)) for i, ((a, b_, ic, c), (x, y)) in enumerate(zip(road, [(720, 260), (500, 115), (250, 230), (90, 80)]))) +
                   '<g transform="translate(30,250) scale(.4)">%s</g>' % icon("flag", CORAL))
    body = (KICK("قبل الإرسال") + H2("قائمة الفحص السريعة (Checklist) قبل إرسال أي أمر", 2) + REC("call", **CHK_REC) +
            '<div style="background:%s;color:#fff;border-radius:6mm;padding:4.5mm 6mm"><div style="font:900 12pt Cairo;color:%s;margin-bottom:1.5mm">راجع هذه النقاط الخمس خلال 5 ثوانٍ قبل الضغط على زر الإرسال</div>%s</div>' % (INK, LIME, chk_html) +
            '<div class="mt6"></div>' + H2("خريطة الطريق: كيف تواصل تطوير مهاراتك بعد إنهاء هذا الكتاب؟", 3) + REC("steps", items=[(a, b_) for a, b_, _, _ in road]) +
            FIG(road_svg, 50, "أربع محطات لرحلة تعلّم لا تتوقف", alt="خريطة الطريق") + '<div class="mt2"></div>' +
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">%s</div>' % "".join(
                '<div style="background:#fff;border-radius:4mm;border-right:2mm solid %s;padding:2.5mm 3.5mm"><div style="font:900 10.5pt/1.35 Cairo">%d. %s</div><div style="font:500 9.2pt/1.65 Plex;color:#2B2547">%s</div></div>' % (c, i + 1, a, b_)
                for i, (a, b_, ic, c) in enumerate(road)))
    add(7, body)

    # conclusion
    reset()
    bleed = '<div class="full" style="background:%s"></div>' % VIO
    body = ('<div style="color:#fff;display:flex;flex-direction:column;height:100%%">' +
            '<div class="kick" style="color:%s">الخاتمة</div>' % LIME + H1("خاتمة الكتاب").replace("<h1>", '<h1 style="font-size:40pt;color:#fff">') +
            P("عندما بدأنا هذه الرحلة، انطلقنا من حقيقة بسيطة: **الذكاء الاصطناعي ليس حكراً على المبرمجين ولا الخبراء؛ إنه أداة صُنعت لتكون في خدمة كل إنسان.**", "big").replace('<p class="big">', '<p class="big" style="color:#fff">') +
            P("لقد تعلّمتَ (أنتَ أو أنتِ) في هذا الكتاب كيف تكسر حاجز الخوف التقني، وكيف تحوّل أفكارك العفوية إلى أوامر واضحة، وكيف تستثمر الذكاء الاصطناعي في التعلّم والعمل والتخطيط والإبداع، وكيف تحمي نفسك من أخطائه وتحافظ على خصوصيتك.").replace("<p class=\"\">", '<p style="color:#E7E2FF;font-size:11.5pt">') +
            FIG(svg(800, 400, bot(320, 90, 1.3, LIME, INK, VIO, "happy") + person(100, 110, 1.05, CORAL, SKIN, HAIR, "short", "wave") + person(580, 110, 1.05, CYAN, SKIN2, HAIR, "hijab", "phone") +
                    "".join(sparkle(x, y, s, c) for x, y, s, c in [(80, 60, 22, LIME), (720, 70, 18, WHITE), (400, 30, 14, PINK), (740, 360, 20, LIME)])), 78, None, alt="القارئ والمساعد الذكي") +
            '<div class="grow"></div>' +
            '<div style="background:#fff;color:%s;border-radius:6mm;padding:6mm 7mm;position:relative">' % INK +
            '<span class="pill" style="background:%s;color:%s">كلمتنا الأخيرة لك</span>' % (LIME, INK) +
            '<p style="font:700 12.5pt/1.8 Cairo;margin-top:2.5mm;text-align:right">تذكّر دائماً القاعدة الذهبية التي رافقتنا من الصفحة الأولى: الذكاء الاصطناعي مساعد شديد الذكاء وسريع التنفيذ، لكنه لا يقرأ أفكارك؛ <mark>كلما كان طلبك أوضح وأكثر تحديداً، كانت نتيجته أقرب لما تتخيله.</mark></p>'
            '<p style="font:500 11pt/1.8 Plex;margin:0">افتح نافذة المحادثة الآن، وجرّب أحد قوالب هذا الكتاب في أول مهمة تواجهك اليوم — <b>فالمعرفة الحقيقية تبدأ مع أول أمر تكتبه بنفسك!</b></p>'
            '<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:4mm;border-top:.4mm solid #E3DDF0;padding-top:3mm"><div><div style="font:700 8.5pt Cairo;color:#8A84A3">تم تأليف وإعداد هذا الكتاب بواسطة</div><div style="font:900 17pt Cairo">الأستاذ حمزة علي</div></div>'
            '<div style="font:900 30pt/1 Cairo;color:%s">”</div></div></div></div>' % VIO)
    rec("gold", title="كلمتنا الأخيرة لك", text="تذكّر دائماً القاعدة الذهبية التي رافقتنا من الصفحة الأولى: الذكاء الاصطناعي مساعد شديد الذكاء وسريع التنفيذ، لكنه لا يقرأ أفكارك؛ كلما كان طلبك أوضح وأكثر تحديداً، كانت نتيجته أقرب لما تتخيله.\nافتح نافذة المحادثة الآن، وجرّب أحد قوالب هذا الكتاب في أول مهمة تواجهك اليوم — فالمعرفة الحقيقية تبدأ مع أول أمر تكتبه بنفسك!\nتم تأليف وإعداد هذا الكتاب بواسطة: الأستاذ حمزة علي")
    TOC_PAGES[8] = len(PAGES) + 1
    add(8, {"bleed": bleed, "body": body}, dark=True)

def back_cover():
    reset()
    bleed = ('<div class="full" style="background:%s"></div><div class="full" style="background:radial-gradient(100mm 100mm at 20%% 85%%,#6B2BFF88,transparent 70%%)"></div>' % INK)
    learn = ["كيف يفهم الذكاء الاصطناعي أوامرك — ولماذا لا يقرأ أفكارك.", "الصيغة الذهبية: 6 عناصر تصنع أي أمر احترافي.", "تقنيات الخبراء: الأمثلة، التفكير خطوة بخطوة، سلاسل الأوامر.",
             "أوامر جاهزة للدراسة والعمل والكتابة وتنظيم الوقت.", "وصف الصور باحتراف بالعناصر الخمسة.", "تفادي «الهلوسة» وحماية خصوصيتك.", "مكتبة من 35 قالباً جاهزاً للنسخ والتعديل."]
    body = '''
<div style="position:absolute;inset:0;padding:18mm 16mm 14mm;display:flex;flex-direction:column;color:#fff">
  <div style="font:900 11pt Cairo;color:#C6F432">هندسة الأوامر · Prompt Engineering</div>
  <div style="font:900 25pt/1.4 Cairo;margin-top:3mm">لماذا يحصل شخص على إجابات <span style="color:#C6F432">مذهلة</span>،<br>وآخر على إجابات <span style="color:#9C97AE">عادية</span>؟</div>
  <div style="font:500 12pt/1.8 Plex;color:#DDD8F0;margin-top:4mm">السر ليس في البرمجة ولا في الشهادات التقنية، بل في مهارة تواصل واحدة بسيطة وقوية: <b style="color:#fff">فن صياغة الطلب</b>. هذا الدليل العملي يأخذك من الصفر إلى الاستخدام الواعي والعملي للذكاء الاصطناعي في دراستك وعملك وحياتك اليومية — وحتى تكسب منه المال وتحصل على دخل إضافي.</div>
  <div style="margin-top:6mm;font:900 12pt Cairo;color:#C6F432">ستتعلّم في هذا الكتاب:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm;margin-top:2mm">%s</div>
  <div class="fillsvg" style="flex:1;margin:4mm -4mm 0;min-height:0">%s</div>
  <div style="background:#C6F432;color:#120E2A;border-radius:6mm;padding:5mm 6mm;font:800 12pt/1.7 Cairo">«الذكاء الاصطناعي يشبه مساعداً شديد الذكاء وسريع التنفيذ، لكنه لا يقرأ أفكارك؛ كلما كان طلبك أوضح، كانت نتيجته أقرب لما تتخيله.»</div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:6mm">
    <div><div style="font:700 8.5pt Cairo;color:#B9AEF0">تأليف</div><div style="font:900 16pt Cairo">الأستاذ حمزة علي</div><div style="font:600 9pt Plex;color:#B9AEF0">دليل تعليمي عام لكل المهتمين والمستخدمين والطلاب</div></div>
    <div style="width:42mm;height:24mm;background:#fff;border-radius:2mm;display:grid;place-items:center;font:700 7pt Cairo;color:#9C97AE">مساحة الباركود / ISBN</div>
  </div>
  <div style="margin-top:3.5mm;font:500 7pt/1.6 Plex;color:#8F88B5">Google Gemini وClaude وChatGPT وDeepSeek وHiggsfield علامات تجارية مملوكة لأصحابها، وتُذكر في هذا الكتاب للتعريف فقط دون أي ارتباط أو رعاية.</div>
</div>''' % ("".join('<div style="display:flex;gap:2mm;font:600 9.8pt/1.55 Plex"><span style="color:#C6F432;font-weight:900">✦</span>%s</div>' % l for l in learn), back_art())
    rec("cover")
    add(0, {"bleed": bleed, "body": body}, kind="cover", dark=True, folio=False, rh=False, doc_image=True, title="الغلاف الخلفي")
