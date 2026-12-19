"""EverAmen Pinterest pin generator (1000x1500).

Usage examples:
  python3 kit/pin.py photo out.jpg --photo kit/photos/cards_kid.jpg --color navy \
      --head "52 Bible Verses for Kids" --sub "One card a week" --s1 "2027" --s2 "GOAL" --cy 0.5
  python3 kit/pin.py verse out.jpg --top "New Year" --text "They are new every morning." \
      --ref "Lamentations 3:23" --cta "52 Bible Verse Cards for Kids" --color green
Quote scripture only from the World English Bible (public domain).
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(K, "fonts") + "/"
W, H = 1000, 1500
COL = {"red": (158, 27, 50), "green": (31, 92, 62), "navy": (31, 58, 95)}
GOLD, WHITE, CREAM, INK = (240, 190, 70), (255, 255, 255), (251, 246, 236), (40, 45, 60)
def font(n, s): return ImageFont.truetype(F + n, s)
def pf(s, w="Regular", it=False):
    f = ImageFont.truetype(F + ("PlayfairDisplay-Italic-VF.ttf" if it else "PlayfairDisplay-VF.ttf"), s)
    f.set_variation_by_name(("Italic" if w == "Regular" else w + " Italic") if it else w); return f
def wrap(d, text, f, mw):
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= mw: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur); return lines
def cover(path, w, h, cy):
    im = Image.open(path).convert("RGB"); sc = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.LANCZOS)
    l = (im.width - w) // 2; t = int((im.height - h) * cy); return im.crop((l, t, l + w, t + h))
def sticker(im, cx, cy, r, l1, l2, col):
    d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([cx - r + 6, cy - r + 10, cx + r + 6, cy + r + 10], fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im.paste(sh, (0, 0), sh)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=WHITE, width=8)
    for t, nm, sz, dy in ((l1, "Fredoka-Medium.ttf", int(r * 0.27), -0.38), (l2, "Fredoka-Bold.ttf", int(r * 0.36), -0.06)):
        f = font(nm, sz)
        while d.textlength(t, font=f) > r * 1.6: sz -= 2; f = font(nm, sz)
        d.text((cx - d.textlength(t, font=f) / 2, cy + r * dy), t, font=f, fill=col)
def photo_pin(out, a):
    color = COL[a.color]; split = 900
    im = Image.new("RGB", (W, H), color); im.paste(cover(a.photo, W, split, a.cy), (0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, split - 10, W, split], fill=GOLD)
    size = 104
    while True:
        f = font("Fredoka-Bold.ttf", size); ls = wrap(d, a.head, f, W - 110)
        if len(ls) <= 3: break
        size -= 4
    lh = f.size * 1.12; total = lh * len(ls) + 70; y = split + (H - split - 70 - total) / 2 + 20
    for ln in ls: d.text((W / 2 - d.textlength(ln, font=f) / 2, y), ln, font=f, fill=WHITE); y += lh
    fs = font("Fredoka-Medium.ttf", 44)
    while d.textlength(a.sub, font=fs) > W - 120: fs = font("Fredoka-Medium.ttf", fs.size - 2)
    d.text((W / 2 - d.textlength(a.sub, font=fs) / 2, y + 14), a.sub, font=fs, fill=GOLD)
    ft = font("Nunito-Bold.ttf", 28); t = "EverAmen on Etsy"; d.text((W / 2 - d.textlength(t, font=ft) / 2, H - 52), t, font=ft, fill=(230, 220, 210))
    if a.s1 or a.s2: sticker(im, W - 150, split - 40, 120, a.s1, a.s2, color)
    im.save(out, quality=90)
def verse_pin(out, a):
    color = COL[a.color]; gold = (184, 134, 50)
    bg = Image.open(os.path.join(K, "photos/verse_background.jpg")).convert("RGB")
    bg = bg.resize((W, int(W * bg.height / bg.width))); im = Image.new("RGB", (W, H), CREAM); im.paste(bg.crop((0, 0, W, H)), (0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 150, W - 90, H - 150], radius=40, fill=(255, 252, 245), outline=gold, width=3)
    t = a.top.upper(); f = font("Lato-Bold.ttf", 34); d.text((W / 2 - d.textlength(t, font=f) / 2, 230), t, font=f, fill=color)
    d.line([W / 2 - 60, 295, W / 2 + 60, 295], fill=gold, width=3)
    size = 72
    while True:
        f = pf(size, "Regular", True); ls = wrap(d, "“" + a.text + "”", f, W - 300)
        if len(ls) * size * 1.35 < 560 or size < 44: break
        size -= 4
    y = 760 - len(ls) * size * 1.35 / 2
    for ln in ls: d.text((W / 2 - d.textlength(ln, font=f) / 2, y), ln, font=f, fill=INK); y += size * 1.35
    f = pf(46, "Bold"); d.text((W / 2 - d.textlength(a.ref, font=f) / 2, y + 30), a.ref, font=f, fill=color)
    f = font("Lato-Regular.ttf", 26); t = "World English Bible"; d.text((W / 2 - d.textlength(t, font=f) / 2, y + 95), t, font=f, fill=(130, 120, 105))
    f = font("Lato-Bold.ttf", 34); bw = d.textlength(a.cta, font=f) + 80
    d.rounded_rectangle([W / 2 - bw / 2, H - 270, W / 2 + bw / 2, H - 190], radius=40, fill=color)
    d.text((W / 2 - d.textlength(a.cta, font=f) / 2, H - 252), a.cta, font=f, fill=WHITE)
    im.save(out, quality=90)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("kind", choices=["photo", "verse"]); p.add_argument("out")
    for k in ("photo", "head", "sub", "s1", "s2", "top", "text", "ref", "cta"): p.add_argument("--" + k, default="")
    p.add_argument("--color", default="navy", choices=list(COL)); p.add_argument("--cy", type=float, default=0.5)
    a = p.parse_args(); (photo_pin if a.kind == "photo" else verse_pin)(a.out, a); print("saved", a.out)
