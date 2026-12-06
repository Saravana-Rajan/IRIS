"""Overlay text fixes for pages 1 and 12 of the Iris deck (run after deck_slides.py).

Usage:  python overlay_fixes.py <deck_with_new_8_9.pdf> <out.pdf>
Needs:  PyMuPDF (pip install pymupdf) and two static IBM Plex Sans TTFs in /tmp/plex:
        plex400.ttf and plex600.ttf, instanced from deck_assets/fonts/IBMPlexSans-var.woff2:
          pip install fonttools brotli
          python -c "from fontTools.ttLib import TTFont; from fontTools.varLib import instancer
          for w in (400, 600):
              f = TTFont('bench/analysis/deck_assets/fonts/IBMPlexSans-var.woff2')
              i = instancer.instantiateVariableFont(f, {'wght': w}); i.flavor = None
              i.save(f'/tmp/plex/plex{w}.ttf')"
Method: redact the stale text (removes it from the text layer, fills with the sampled
background colour, keeps images/vector art), then insert_htmlbox with the same font/size/colour.
"""
import sys
import pymupdf

src, out = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
arch = pymupdf.Archive("/tmp/plex")
CSS = """
@font-face { font-family: plex; src: url(plex400.ttf); font-weight: normal; }
@font-face { font-family: plex; src: url(plex600.ttf); font-weight: bold; }
* { font-family: plex; margin: 0; padding: 0; }
b { font-weight: bold; }
"""


def bg(page, x, y):
    pix = page.get_pixmap(clip=pymupdf.Rect(x, y, x + 1, y + 1), dpi=72)
    r, g, b = pix.pixel(0, 0)[:3]
    return (r / 255, g / 255, b / 255)


def patch(page, rect, html, size, color, lh, sample, fill_rect=None):
    fill = bg(page, *sample)
    page.add_redact_annot(fill_rect or rect, fill=fill)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    style = f"font-size:{size}pt; color:{color}; line-height:{lh};"
    spare, scale = page.insert_htmlbox(rect, f'<div style="{style}">{html}</div>',
                                       css=CSS, archive=arch, scale_low=1)
    print("spare", spare, "scale", scale, "fill", fill)
    if spare < 0:
        raise SystemExit("overflow")


# Cover (page 1): text lines y 483..564, x 111.8..745; box ends ~x 765, y 583
p = doc[0]
patch(p, pymupdf.Rect(111.8, 482.5, 752, 572),
      "Our benchmark found: Gemini 3.8 Flash is right only <b>61%</b> of the time "
      "from pictures (<b>11%</b> with the <b>wrong picture</b>), yet says it is "
      "<b>96% sure</b>. So Iris checks every AI answer with exact geometry.",
      20.2, "#1a1a1a", 1.4, (105, 475), pymupdf.Rect(111, 482.5, 752, 565))

# Page 12 limitations
p = doc[11]
patch(p, pymupdf.Rect(332, 249, 765, 302),
      "298 picture questions per complete model, 45 per control, "
      "7–72 per category: some intervals stay wide.",
      15.8, "#6a6a6a", 1.42, (330, 248))
patch(p, pymupdf.Rect(332, 392.5, 765, 424),
      "3 complete Gemini runs + 3 partial Gemini 4 runs.",
      15.8, "#6a6a6a", 1.42, (330, 393))

# Headline: TextWriter (no ligature shaping, so "fi" stays searchable); baseline from original
fill = bg(p, 88, 114)
p.add_redact_annot(pymupdf.Rect(89, 118, 900, 174), fill=fill)
p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
tw = pymupdf.TextWriter(p.rect)
tw.append((90.0, 160.5), "A first measurement on synthetic scenes.",
          font=pymupdf.Font(fontfile="/tmp/plex/plex400.ttf"), fontsize=46.5)
tw.write_text(p, color=(0x1a / 255, 0x1a / 255, 0x1a / 255))
patch(p, pymupdf.Rect(874.3, 346, 1302, 396),
      "Finish the Gemini 4 runs; add thinking levels through the same CLI and controls.",
      15.8, "#6a6a6a", 1.42, (872, 346), pymupdf.Rect(874, 348, 1320, 392))

doc.save(out, garbage=3, deflate=True)
