"""Make a listing-card cover: trim white margins, fit onto a white 16:10 canvas.
Usage: make_cover.py <in.png> <out.png>"""
import sys
from PIL import Image, ImageChops
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
bbox = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 20 else 0).getbbox()
if bbox:
    im = im.crop(bbox)
W, H, pad = 1200, 750, 40
s = min((W - 2 * pad) / im.width, (H - 2 * pad) / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
canvas = Image.new("RGB", (W, H), "white")
canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
canvas.save(out, optimize=True)
