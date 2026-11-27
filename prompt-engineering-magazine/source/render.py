# -*- coding: utf-8 -*-
import sys, os, json, subprocess, pickle, importlib
sys.path.insert(0, os.path.dirname(__file__))
import kit, book
from book import PAGES, TOC_PAGES

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

def build(sections):
    book.cover(); book.card_page(); book.toc_page()
    for mod, fn in sections:
        getattr(importlib.import_module(mod), fn)()
    if "back_cover" in dir(book) or True:
        try:
            importlib.import_module("content7").back_cover()
        except (ImportError, AttributeError):
            pass

def html_doc(bleed):
    body = "".join(p["html"] for p in PAGES)
    for ch, pg in TOC_PAGES.items():
        body = body.replace("{P%d}" % ch, "%02d" % pg)
    for ch in range(9):
        body = body.replace("{P%d}" % ch, "—")
    return '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (kit.css(bleed), body)

SECTIONS = [("content1", "intro_pages"), ("content1", "ch1_pages")]
for m in ["content2", "content3", "content4", "content5", "content6", "content7"]:
    if os.path.exists(os.path.join(os.path.dirname(__file__), m + ".py")):
        SECTIONS.append((m, "pages"))

if __name__ == "__main__":
    build(SECTIONS)
    for b, name in [(0, "book.html"), (3, "book_bleed.html")]:
        open(os.path.join(OUT, name), "w").write(html_doc(b))
    pickle.dump([dict(doc=p["doc"], kind=p["kind"], ch=p["ch"], num=p["num"], doc_image=p["doc_image"], title=p["title"]) for p in PAGES],
                open(os.path.join(OUT, "pages.pkl"), "wb"))
    json.dump(kit.FIGS, open(os.path.join(OUT, "figs.json"), "w"))
    print("pages:", len(PAGES))
