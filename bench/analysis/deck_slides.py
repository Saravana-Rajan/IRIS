#!/usr/bin/env python3
"""Render benchmark-results slides in the Iris deck style and merge them into a copy of the deck.

Slide A  "Frontier model results"  : accuracy_by_model chart + 3 key-finding bullets
Slide B  "Where models fail"       : category heatmap + 2 bullets

Pipeline: HTML template (IBM Plex, white + pink/purple theme, 1920x1080 CSS px = 1440x810 pt,
same as the original Chromium-made deck) -> headless Chromium --print-to-pdf -> pypdfium2 page
surgery on a COPY of the deck. The original deck is never written.

Requires: pypdfium2 + Pillow (both in server/.venv), a Chromium/Chrome binary (Playwright's cached
"Google Chrome for Testing" is auto-detected; override with --chrome or $CHROME).

Usage (real inputs):
  server/.venv/bin/python bench/analysis/deck_slides.py \
      --findings bench/analysis/deck_assets/findings.json \
      --accuracy-chart bench/results/accuracy_by_model.png \
      --heatmap bench/results/category_heatmap.png

Smoke test with placeholder charts/bullets:
  server/.venv/bin/python bench/analysis/deck_slides.py --placeholders

findings JSON shape (see deck_assets/findings.example.json):
  {"slide_a": {"kicker": "...", "title": "...", "bullets": [{"icon": "check|cross|warn|dot",
               "title": "...", "text": "... **bold** ..."}, ...], "note": "...", "callout": "..."},
   "slide_b": {... same keys, 2 bullets ...}}
  A bullet may also be a plain string. Omit "slide_b" (or --heatmap) to render only slide A.

Placement (default --mode auto): slide A replaces the deck's single-model "Results ·" page and
slide B replaces its "Findings ·" page (detected from page text). If a page is not found the slide
is inserted after the benchmark section instead. --mode insert keeps the old pages and inserts the
new slides after --after N (default: after the detected findings/results page).
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "deck_assets"
DEFAULT_DECK = Path.home() / "Downloads" / "Iris-Techjays-Solution-Deck.pdf"
DEFAULT_OUT = Path.home() / "Downloads" / "Iris-Techjays-Solution-Deck-v2.pdf"
MAX_BYTES = 4 * 1024 * 1024

DEFAULTS = {
    "slide_a": {"kicker": "Results · six Gemini models on Vertex AI",
                "title": "Frontier model results."},
    "slide_b": {"kicker": "Findings · where models fail",
                "title": "Where models fail."},
}

# --------------------------------------------------------------------------- HTML

CSS = r"""
@font-face { font-family: 'Plex'; src: url('{FONTS}/IBMPlexSans-var.woff2') format('woff2');
             font-weight: 100 700; font-style: normal; }
@font-face { font-family: 'PlexMono'; src: url('{FONTS}/IBMPlexMono-400.woff2') format('woff2');
             font-weight: 400; }
@page { size: 1920px 1080px; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1920px; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Plex', 'IBM Plex Sans', 'Helvetica Neue', Arial, sans-serif; color: #1b1b1f; }
.slide { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #fff;
         page-break-after: always; break-after: page; }
.slide:last-child { page-break-after: auto; break-after: auto; }
.glow { position: absolute; inset: 0; pointer-events: none;
  background:
    radial-gradient(ellipse 560px 420px at 1740px 70px, rgba(233,220,252,.95) 0%, rgba(243,232,253,.55) 45%, rgba(255,255,255,0) 100%),
    radial-gradient(ellipse 900px 700px at 1900px 0px, rgba(253,228,247,.85) 0%, rgba(254,240,250,.45) 50%, rgba(255,255,255,0) 100%); }
.pill { position: absolute; left: 120px; top: 93px; height: 38px; display: inline-flex; align-items: center;
        gap: 10px; padding: 0 16px 0 15px; border-radius: 19px; background: #faf5ff; border: 1.5px solid #eadcfb;
        color: #7a2fd6; font-size: 19px; font-weight: 600; letter-spacing: .1px; white-space: nowrap; }
.pill::before { content: ''; width: 8px; height: 8px; border-radius: 50%; background: #c77df5; }
h1 { position: absolute; left: 118px; top: 150px; right: 120px; font-size: 64px; font-weight: 400;
     letter-spacing: -0.6px; line-height: 1.12; color: #19191d; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.body { position: absolute; left: 120px; right: 120px; top: 268px; bottom: 112px; display: flex; gap: 44px; }
.chart { flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; }
.chart .frame { flex: 1 1 auto; min-height: 0; border-radius: 18px; border: 1.5px solid #ecebf0; background: #fff;
                display: flex; align-items: center; justify-content: center; padding: 18px; }
.chart img { max-width: 100%; max-height: 100%; object-fit: contain; display: block; }
.chart .label { font-size: 17px; font-weight: 500; letter-spacing: 1.6px; color: #6d6c74; text-transform: uppercase;
                margin: 0 0 12px 2px; }
.note { font-size: 16.5px; color: #8b8a92; line-height: 1.4; margin: 12px 2px 0; }
.side { flex: 0 0 {SIDEW}px; display: flex; flex-direction: column; gap: 18px; }
.card { background: #f4f3f6; border-radius: 18px; padding: 26px 28px 26px 26px; display: flex; gap: 22px; align-items: flex-start; }
.ico { flex: 0 0 auto; width: 44px; height: 44px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
       font-size: 24px; font-weight: 600; line-height: 1; }
.ico.check { background: #e6f6ea; color: #2f9e57; }
.ico.cross { background: #fde8ea; color: #d8364a; }
.ico.warn  { background: #fff1dc; color: #d98a14; }
.ico.dot   { background: #f1e6fd; color: #9b4de8; }
.ico.dot::before { content: ''; width: 12px; height: 12px; border-radius: 50%; background: #b57af2; }
.card .t { font-size: 26px; font-weight: 500; color: #1b1b1f; line-height: 1.25; margin: 4px 0 6px; }
.card .d { font-size: 20.5px; color: #55545c; line-height: 1.45; }
.card .d b, .card .t b, .callout b { font-weight: 600; color: #19191d; }
.callout { margin-top: auto; position: relative; border-radius: 18px; padding: 22px 26px; font-size: 23px; line-height: 1.4;
           background: linear-gradient(#fff, #fff) padding-box, linear-gradient(100deg, #b07af2, #ff5cd6 60%, #8ab4ff) border-box;
           border: 2px solid transparent; }
.footer { position: absolute; left: 120px; right: 120px; bottom: 34px; height: 30px; display: flex; align-items: center;
          justify-content: space-between; color: #8b8a92; font-size: 17.5px; }
.footer .brand { display: flex; align-items: center; gap: 13px; }
.footer img { width: 25px; height: 25px; }
.footer .pg { font-family: 'PlexMono', monospace; font-size: 16px; letter-spacing: .5px; }
"""

ICONS = {"check": "&#10003;", "cross": "&#10005;", "warn": "!", "dot": ""}


def _rich(text: str) -> str:
    """Escape, then **bold** -> <b>bold</b>."""
    s = html.escape(str(text or ""), quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def _bullet_html(b) -> str:
    if isinstance(b, str):
        b = {"text": b}
    icon = b.get("icon", "dot")
    if icon not in ICONS:
        icon = "dot"
    t = f'<div class="t">{_rich(b["title"])}</div>' if b.get("title") else ""
    d = f'<div class="d">{_rich(b["text"])}</div>' if b.get("text") else ""
    return f'<div class="card"><div class="ico {icon}">{ICONS[icon]}</div><div>{t}{d}</div></div>'


def _slide_html(spec: dict, chart_uri: str, page_no: int, chart_label: str) -> str:
    bullets = "".join(_bullet_html(b) for b in spec.get("bullets", []))
    note = f'<div class="note">{_rich(spec["note"])}</div>' if spec.get("note") else ""
    callout = f'<div class="callout">{_rich(spec["callout"])}</div>' if spec.get("callout") else ""
    label = spec.get("chart_label", chart_label)
    label_html = f'<div class="label">{_rich(label)}</div>' if label else ""
    return f"""
<section class="slide">
  <div class="glow"></div>
  <div class="pill">{_rich(spec['kicker'])}</div>
  <h1>{_rich(spec['title'])}</h1>
  <div class="body">
    <div class="chart">{label_html}<div class="frame"><img src="{chart_uri}"></div>{note}</div>
    <div class="side">{bullets}{callout}</div>
  </div>
  <div class="footer"><div class="brand"><img src="{(ASSETS / 'logo.png').as_uri()}">Iris · Techjays</div>
    <div class="pg">{page_no:02d}</div></div>
</section>"""


def build_html(slides: list[tuple[dict, str, int, str]], side_w: int) -> str:
    css = CSS.replace("{FONTS}", (ASSETS / "fonts").as_uri()).replace("{SIDEW}", str(side_w))
    body = "".join(_slide_html(*s) for s in slides)
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"


# --------------------------------------------------------------------------- images


def prep_chart(src: Path, dst_dir: Path, name: str, max_w: int = 2400, jpeg_q: int | None = None) -> Path:
    """Flatten onto white, cap width, keep PNG unless large (then JPEG) to keep the PDF small."""
    from PIL import Image

    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    png = dst_dir / f"{name}.png"
    im.save(png, optimize=True)
    if jpeg_q is None and png.stat().st_size <= 900_000:
        return png
    jpg = dst_dir / f"{name}.jpg"
    im.save(jpg, quality=jpeg_q or 90, optimize=True, subsampling=0)
    return jpg


# --------------------------------------------------------------------------- chromium


def find_chrome(explicit: str | None) -> str:
    cands = [explicit, os.environ.get("CHROME")]
    cache = Path.home() / "Library/Caches/ms-playwright"
    if not cache.exists():
        cache = Path.home() / ".cache/ms-playwright"
    for d in sorted(cache.glob("chromium-*"), reverse=True):
        cands += [str(p) for p in d.glob("chrome-mac*/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing")]
        cands += [str(p) for p in d.glob("chrome-linux*/chrome")]
    cands += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("chromium") or "", shutil.which("google-chrome") or "", shutil.which("chrome") or ""]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("No Chromium/Chrome found: pass --chrome PATH or set $CHROME")


def html_to_pdf(chrome: str, html_path: Path, pdf_path: Path, workdir: Path) -> None:
    cmd = [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--no-pdf-header-footer",
           "--allow-file-access-from-files", f"--user-data-dir={workdir / 'chrome-profile'}",
           "--run-all-compositor-stages-before-draw", "--virtual-time-budget=8000",
           f"--print-to-pdf={pdf_path}", html_path.as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        sys.exit(f"Chromium print failed (rc={r.returncode}):\n{r.stderr[-2000:]}")


# --------------------------------------------------------------------------- deck surgery


def page_texts(pdf) -> list[str]:
    out = []
    for i in range(len(pdf)):
        tp = pdf[i].get_textpage()
        out.append(tp.get_text_range())
        tp.close()
    return out


KICKER_RE = re.compile(r"^\s*([A-Z][\w&’' -]+ · .+)$", re.M)


def kicker(text: str) -> str:
    """The slide's pill label ('Results · ...'); pdfium's text order is not visual order, so search."""
    for m in KICKER_RE.finditer(text):
        k = m.group(1).strip()
        if k.upper() != k and not k.startswith("Iris · Techjays"):  # skip ALL-CAPS chart labels, footer
            return k
    return next((ln.strip() for ln in text.splitlines() if ln.strip()), "")


def detect(texts: list[str]) -> dict:
    """0-based indices of the single-model results page, findings page and benchmark section end."""
    res = fin = None
    for i, t in enumerate(texts):
        k = kicker(t).lower()
        if res is None and k.startswith("results") and ("%" in t):
            res = i
        if fin is None and k.startswith("findings"):
            fin = i
    bench_end = None
    for i, t in enumerate(texts):
        k = kicker(t).lower()
        if any(w in k for w in ("meaningful variation", "validity", "sample tasks", "benchmark")):
            bench_end = i
    return {"results": res, "findings": fin, "bench_end": bench_end}


def is_single_model(text: str) -> bool:
    return bool(re.search(r"gemini\s*[\d.]+\s*flash", text, re.I)) and not re.search(r"six|6 models|frontier", text, re.I)


def plan(texts, mode, after, n_new, force_pages):
    """Return (ops description, list of (kind, index)) where final order is built from it."""
    d = detect(texts)
    n = len(texts)
    order = [("old", i) for i in range(n)]
    notes = []
    if force_pages:
        targets = force_pages[:n_new]
        for j, p in enumerate(targets):
            order[p] = ("new", j)
            notes.append(f"slide {'AB'[j]} REPLACES original page {p + 1} ({kicker(texts[p])!r})")
        return order, notes, d
    if mode == "auto":
        targets = [d["results"], d["findings"]][:n_new]
        # the findings page reports the same old run, so it inherits the results page's verdict
        old_run = d["results"] is not None and is_single_model(texts[d["results"]])
        ok = old_run and all(t is not None and not re.search(r"six|6 models|frontier", texts[t], re.I)
                             for t in targets)
        if ok and len(set(targets)) == len(targets):
            for j, p in enumerate(targets):
                order[p] = ("new", j)
                notes.append(f"slide {'AB'[j]} REPLACES original page {p + 1} ({kicker(texts[p])!r})")
            return order, notes, d
        notes.append("no single-model results/findings page found; inserting instead")
    if after is None:
        cand = [x for x in (d["findings"], d["results"], d["bench_end"]) if x is not None]
        after = (max(cand) + 1) if cand else n
    pos = after  # insert after 1-based page `after` == before 0-based index `after`
    order = order[:pos] + [("new", j) for j in range(n_new)] + order[pos:]
    notes.append(f"slides inserted after original page {pos} ({kicker(texts[pos - 1])!r})" if pos else "inserted at start")
    return order, notes, d


def assemble(deck: Path, new_pdf: Path, order, out: Path) -> None:
    import pypdfium2 as pdfium

    src = pdfium.PdfDocument(str(deck))
    new = pdfium.PdfDocument(str(new_pdf))
    # Work on the source doc in place (in memory) so shared resources are not duplicated:
    # delete replaced pages, then import new ones at their final positions (ascending).
    keep = [i for k, i in order if k == "old"]
    for i in sorted(set(range(len(src))) - set(keep), reverse=True):
        src.del_page(i)
    for pos, (k, j) in enumerate(order):
        if k == "new":
            src.import_pages(new, [j], index=pos)
    tmp = out.with_suffix(".tmp.pdf")
    src.save(str(tmp))
    src.close()
    new.close()
    os.replace(tmp, out)


# --------------------------------------------------------------------------- placeholders


def make_placeholders(d: Path) -> tuple[Path, Path, Path]:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    models = ["gemini-4-argon", "gemini-4-carbon", "gemini-4-neon", "gemini-4-hydrogen",
              "gemini-3.8-flash", "gemini-3.5-flash-lite"]
    acc = [0.71, 0.68, 0.64, 0.62, 0.58, 0.44]
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    ax.barh(models[::-1], acc[::-1], color=["#ff5cd6"] + ["#b07af2"] * 4 + ["#1b1b1f"])
    ax.set_xlim(0, 1)
    ax.set_title("PLACEHOLDER accuracy by model (with pictures)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    a = d / "accuracy_by_model.png"
    fig.savefig(a)
    plt.close(fig)

    cats = ["Clash id", "Relationships", "Spatial", "Element sel.", "Movement", "New clash", "Opening", "Resolution"]
    rng = np.random.default_rng(0)
    m = rng.uniform(0.2, 1.0, (len(models), len(cats)))
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    ax.imshow(m, cmap="RdPu", vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(cats)), cats, rotation=30, ha="right")
    ax.set_yticks(range(len(models)), models)
    for i in range(len(models)):
        for j in range(len(cats)):
            ax.text(j, i, f"{m[i, j]:.0%}", ha="center", va="center", fontsize=9)
    ax.set_title("PLACEHOLDER category heatmap")
    fig.tight_layout()
    h = d / "category_heatmap.png"
    fig.savefig(h)
    plt.close(fig)

    f = d / "findings.json"
    shutil.copy(ASSETS / "findings.example.json", f)
    return f, a, h


# --------------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--findings", type=Path, help="JSON with slide_a / slide_b text")
    ap.add_argument("--accuracy-chart", type=Path, help="accuracy_by_model.png")
    ap.add_argument("--heatmap", type=Path, help="category_heatmap.png (omit to render slide A only)")
    ap.add_argument("--deck", type=Path, default=DEFAULT_DECK)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--mode", choices=["auto", "insert"], default="auto")
    ap.add_argument("--after", type=int, help="insert mode: 1-based page to insert after")
    ap.add_argument("--replace-pages", help="explicit 1-based pages to replace, e.g. 8,9 (A,B)")
    ap.add_argument("--side-width", type=int, default=640, help="bullet column width in px (of 1920)")
    ap.add_argument("--chrome", help="Chromium/Chrome binary")
    ap.add_argument("--slides-pdf", type=Path, help="also save the rendered new slides here")
    ap.add_argument("--keep-html", type=Path, help="also save the slide HTML here (for tweaking)")
    ap.add_argument("--placeholders", action="store_true", help="smoke test with generated placeholder inputs")
    a = ap.parse_args()

    import pypdfium2 as pdfium

    deck, out = a.deck.expanduser().resolve(), a.out.expanduser().resolve()
    if deck == out:
        sys.exit("--out must differ from --deck (never overwrite the original deck)")
    if not deck.exists():
        sys.exit(f"deck not found: {deck}")

    work = Path(tempfile.mkdtemp(prefix="deck_slides_"))
    try:
        if a.placeholders:
            a.findings, a.accuracy_chart, a.heatmap = make_placeholders(work)
        if not (a.findings and a.accuracy_chart):
            sys.exit("need --findings and --accuracy-chart (or --placeholders)")
        spec = json.loads(a.findings.read_text())
        for key in ("slide_a", "slide_b"):
            if key in spec:
                spec[key] = {**DEFAULTS[key], **spec[key]}
        want_b = bool(a.heatmap) and "slide_b" in spec
        if "slide_a" not in spec:
            sys.exit("findings JSON needs a 'slide_a' object")

        src = pdfium.PdfDocument(str(deck))
        texts = page_texts(src)
        src.close()
        force = [int(x) - 1 for x in a.replace_pages.split(",")] if a.replace_pages else None
        n_new = 2 if want_b else 1
        order, notes, det = plan(texts, a.mode, a.after, n_new, force)
        new_pos = {j: pos + 1 for pos, (k, j) in enumerate(order) if k == "new"}

        for attempt, q in enumerate((None, 85, 72)):
            charts = [prep_chart(a.accuracy_chart, work, f"acc{attempt}", jpeg_q=q)]
            if want_b:
                charts.append(prep_chart(a.heatmap, work, f"heat{attempt}", jpeg_q=q))
            slides = [(spec["slide_a"], charts[0].as_uri(), new_pos[0], "Accuracy by model · with pictures")]
            if want_b:
                slides.append((spec["slide_b"], charts[1].as_uri(), new_pos[1], "Accuracy by category × model"))
            html_path = work / "slides.html"
            html_path.write_text(build_html(slides, a.side_width), encoding="utf-8")
            slides_pdf = work / "slides.pdf"
            if slides_pdf.exists():
                slides_pdf.unlink()
            html_to_pdf(find_chrome(a.chrome), html_path, slides_pdf, work)
            got = len(pdfium.PdfDocument(str(slides_pdf)))
            if got != n_new:
                sys.exit(f"expected {n_new} rendered slide(s), Chromium produced {got} (text overflow?)")
            assemble(deck, slides_pdf, order, out)
            if out.stat().st_size < MAX_BYTES:
                break
            print(f"output {out.stat().st_size / 1e6:.2f} MB >= 4 MB, recompressing charts...", file=sys.stderr)
        if a.slides_pdf:
            shutil.copy(slides_pdf, a.slides_pdf)
        if a.keep_html:
            shutil.copy(html_path, a.keep_html)

        size = out.stat().st_size
        n_out = len(pdfium.PdfDocument(str(out)))
        print(f"deck:   {deck}  ({len(texts)} pages)")
        print("detect: " + ", ".join(f"{k} page={'-' if v is None else v + 1}" for k, v in det.items()))
        for n in notes:
            print(f"place:  {n}")
        print(f"new slides at output pages: {', '.join(f'{chr(65 + j)}={p}' for j, p in new_pos.items())}")
        print(f"out:    {out}  ({n_out} pages, {size / 1e6:.2f} MB)")
        if size >= MAX_BYTES:
            sys.exit("ERROR: output still >= 4 MB")
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
