#!/usr/bin/env python3
"""Crop each captioned figure (图 N / Fig. N) out of a paper PDF as a PNG.

Usage: .venv/bin/python tools/crop_figures.py <paper.pdf> <out_dir> [zoom]
Groups the images and vector drawings stacked directly above each caption in the
same column, then renders that region. Writes fig-NN.png and captions.tsv.
"""
import re, sys, pathlib
import fitz

pdf, out = sys.argv[1], pathlib.Path(sys.argv[2])
zoom = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
out.mkdir(parents=True, exist_ok=True)
cap_re = re.compile(r"^\s*(图|Fig\.?|Figure)\s*(\d+)")
rows = []
for page in fitz.open(pdf):
    blocks = page.get_text("blocks")
    rects = []
    for x in page.get_images(full=True):
        rects += list(page.get_image_rects(x[0]))
    rects += [d["rect"] for d in page.get_drawings() if d["rect"].width > 3 and d["rect"].height > 3 and d["rect"].width < page.rect.width * 0.95]
    for b in blocks:
        m = cap_re.match(b[4])
        if not m:
            continue
        cap = fitz.Rect(b[:4]); n = int(m.group(2))
        col = fitz.Rect(cap.x0 - 60, 0, cap.x1 + 60, cap.y0 + 2)
        cand = [r for r in rects if r.y1 <= cap.y0 + 2 and r.x0 >= col.x0 - 5 and r.x1 <= col.x1 + 5]
        seed = [r for r in cand if cap.y0 - r.y1 < 30]
        if not seed:
            continue
        u = fitz.Rect(seed[0])
        for r in seed: u |= r
        grew = True
        while grew:
            grew = False
            for r in cand:
                if r not in seed and r.y1 >= u.y0 - 6 and r.y0 < u.y1 and r.x1 > u.x0 and r.x0 < u.x1:
                    seed.append(r); u |= r; grew = True
        # stop at text above: do not climb past body-text blocks
        u = u + (-3, -3, 3, 3)
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=u)
        name = f"fig-{n:02d}.png"; pix.save(out / name)
        rows.append(f"{n}\t{page.number+1}\t{name}\t{' '.join(b[4].split())}")
(out / "captions.tsv").write_text("n\tpage\tfile\tcaption\n" + "\n".join(sorted(rows, key=lambda s: int(s.split('\t')[0]))) + "\n")
print(f"{len(rows)} figures -> {out}")
