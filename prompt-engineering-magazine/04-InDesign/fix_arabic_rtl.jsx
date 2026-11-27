// fix_arabic_rtl.jsx — تشغيل مرة واحدة بعد فتح ملف IDML في InDesign
// Window > Utilities > Scripts > User  (انسخ الملف إلى مجلد Scripts Panel ثم انقر عليه مرتين)
// 1) يضبط اتجاه كل الفقرات من اليمين لليسار مع مُنضِّد World-Ready المناسب للعربية
// 2) يكبّر أي إطار نص فيه نص فائض (Overset) حتى يظهر النص كاملاً
#target indesign
(function () {
    if (app.documents.length === 0) { alert("افتح المستند أولاً"); return; }
    var doc = app.activeDocument, fixed = 0, grown = 0;
    for (var i = 0; i < doc.stories.length; i++) {
        var ps = doc.stories[i].paragraphs;
        if (ps.length === 0) continue;
        try { ps.everyItem().paragraphDirection = ParagraphDirectionOptions.RIGHT_TO_LEFT_DIRECTION; } catch (e) {}
        try { ps.everyItem().composer = "$ID/HL Composer Optyca"; }
        catch (e1) { try { ps.everyItem().composer = "Adobe World-Ready Paragraph Composer"; } catch (e2) {} }
        fixed++;
    }
    var frames = doc.textFrames;
    for (var j = 0; j < frames.length; j++) {
        var tf = frames[j], n = 0;
        if (tf.itemLayer.locked) continue;
        while (tf.overflows && n < 12) {
            var gb = tf.geometricBounds;           // [y1, x1, y2, x2]
            gb[2] = gb[2] + (gb[2] - gb[0]) * 0.15 + 2;
            tf.geometricBounds = gb; n++;
        }
        if (n) grown++;
    }
    alert("تم ✓\nقصص معدّلة: " + fixed + "\nإطارات تم تكبيرها: " + grown);
})();
