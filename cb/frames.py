"""Preview frames for the Top 10 Military Powers 2026 countryball video (16:9 and 9:16)."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from balls import ball, paste_ball

FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FX = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
F = lambda s, b=FB: ImageFont.truetype(b, int(s))
GOLD, RED, WHITE = "#FFC83D", "#E8392B", "white"

# preview data (GFP 2026 order; stats rounded, to be fact-checked for final)
TOP = [("usa", "UNITED STATES", "shades"), ("rus", "RUSSIA", "ushanka"), ("chn", "CHINA", None),
       ("ind", "INDIA", None), ("kor", "SOUTH KOREA", None), ("fra", "FRANCE", "beret"),
       ("jpn", "JAPAN", "headband"), ("gbr", "UNITED KINGDOM", "tophat"), ("tur", "TURKEY", "fez"), ("ita", "ITALY", "chef")]


def bg(W, H, seed=1):
    """Dark military 'war-room' backdrop: gradient + radar grid + vignette."""
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([0, y, W, y], fill=(int(12 + 18 * t), int(22 + 26 * t), int(30 + 22 * t)))
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    step = 60
    for x in range(0, W, step):
        gd.line([x, 0, x, H], fill=(90, 200, 160, 22))
    for y in range(0, H, step):
        gd.line([0, y, W, y], fill=(90, 200, 160, 22))
    cx, cy = W * .5, H * .45
    for r in range(150, int(max(W, H)), 170):
        gd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 200, 160, 30), width=2)
    random.seed(seed)
    for _ in range(14):
        x, y = random.random() * W, random.random() * H
        gd.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(120, 255, 190, 70))
    im = Image.alpha_composite(im.convert("RGBA"), g)
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse([-W * .25, -H * .25, W * 1.25, H * 1.25], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(min(W, H) * .15))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    im = Image.composite(im, dark, v)
    return im


def text(d, s, xy, size, fill=WHITE, anchor="mm", stroke=None, font=FB, sw=None):
    f = F(size, font)
    sw = sw if sw is not None else (max(3, int(size * .09)) if stroke else 0)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke or "black")


def fit(d, s, size, maxw, font=FB):
    while d.textlength(s, font=F(size, font)) > maxw and size > 10:
        size -= 2
    return size


def bubble(im, s, x, y, w, tail, size=38):
    """Comic speech bubble with top-left at (x,y), tail pointing to (tx,ty)."""
    d = ImageDraw.Draw(im)
    f = F(size, FX)
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) > w - 60:
            lines.append(cur); cur = wd
        else:
            cur = t
    lines.append(cur)
    h = len(lines) * size * 1.25 + 44
    tx, ty = tail
    bx = x + w * .3
    d.polygon([(bx, y + h - 6), (bx + 60, y + h - 6), (tx, ty)], fill="white", outline="black")
    d.rounded_rectangle([x, y, x + w, y + h], radius=34, fill="white", outline="black", width=5)
    d.polygon([(bx + 4, y + h - 8), (bx + 56, y + h - 8), (tx, ty)], fill="white")
    d.line([(bx, y + h - 3), (tx, ty), (bx + 60, y + h - 3)], fill="black", width=5)
    for i, ln in enumerate(lines):
        d.text((x + w / 2, y + 22 + size * .6 + i * size * 1.25), ln, font=f, fill="#111", anchor="mm")


def caption(im, s, y, size):
    """Bold karaoke-style subtitle; last word highlighted."""
    d = ImageDraw.Draw(im)
    W = im.width
    words = s.split()
    size = fit(d, s, size, W * .9)
    f = F(size)
    total = d.textlength(s, font=f)
    x = W / 2 - total / 2
    for i, wd in enumerate(words):
        col = GOLD if i == len(words) - 1 else WHITE
        d.text((x, y), wd, font=f, fill=col, anchor="lm", stroke_width=int(size * .12), stroke_fill="black")
        x += d.textlength(wd + " ", font=f)


def stat_row(d, x, y, w, label, val, frac, size, color):
    text(d, label, (x, y), size * .55, fill="#a9c4d4", anchor="lm", font=FX)
    text(d, val, (x + w, y), size * .8, fill=WHITE, anchor="rm")
    by = y + size * .6
    d.rounded_rectangle([x, by, x + w, by + size * .32], radius=int(size * .16), fill=(255, 255, 255, 40))
    d.rounded_rectangle([x, by, x + max(size * .32, w * frac), by + size * .32], radius=int(size * .16), fill=color)


def rank_badge(d, cx, cy, r, n):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline="black", width=6)
    d.ellipse([cx - r * .82, cy - r * .82, cx + r * .82, cy + r * .82], outline="#b8860b", width=4)
    text(d, f"#{n}", (cx, cy + r * .04), r * .95, fill="#111")


# ---------------- frames ----------------
def frame_title(W, H):
    im = bg(W, H)
    d = ImageDraw.Draw(im)
    vert = H > W
    ty = H * (.16 if vert else .17)
    s1 = fit(d, "TOP 10", W * .6, W * .8) if vert else 150
    text(d, "TOP 10", (W / 2, ty), s1 if vert else 150, fill=GOLD, stroke="black")
    l2 = "STRONGEST" if vert else "STRONGEST MILITARIES"
    sz = fit(d, l2, 120, W * .9)
    text(d, l2, (W / 2, ty + (s1 * .75 if vert else 135)), sz, stroke="black")
    if vert:
        sz3 = fit(d, "MILITARIES", 120, W * .9)
        text(d, "MILITARIES", (W / 2, ty + s1 * .75 + sz * 1.05), sz3, stroke="black")
    yb = ty + (s1 * .75 + sz * 2.3 if vert else 255)
    d.rounded_rectangle([W / 2 - 170, yb - 42, W / 2 + 170, yb + 42], radius=40, fill=RED, outline="black", width=5)
    text(d, "2026", (W / 2, yb), 62)
    # lineup
    if vert:
        rows = [TOP[:3], TOP[3:6], TOP[6:10]]
        R = 95
        y0 = H * .55
        for ri, row in enumerate(rows):
            n = len(row)
            for i, (c, name, acc) in enumerate(row):
                x = W / 2 + (i - (n - 1) / 2) * (W * .86 / n)
                rr = R * (1.15 - ri * .12)
                paste_ball(im, ball(c, rr, look=(0, -.1), mood="smug" if c in ("rus", "chn") else "normal", acc=acc), x, y0 + ri * 300)
                text(ImageDraw.Draw(im), str(TOP.index((c, name, acc)) + 1), (x, y0 + ri * 300 + rr * 1.45), 44, fill=GOLD, stroke="black")
    else:
        R = 78
        for i, (c, name, acc) in enumerate(TOP):
            x = W * .07 + i * W * .0956
            y = H * .7 + (abs(i - 4.5) * 8)
            paste_ball(im, ball(c, R, look=((4.5 - i) / 9, -.1), mood="smug" if c in ("rus", "chn") else "normal", acc=acc), x, y)
            text(d, str(i + 1), (x, y + R * 1.55), 40, fill=GOLD, stroke="black")
    return im.convert("RGB")


def frame_rank1(W, H):
    im = bg(W, H, 2)
    d = ImageDraw.Draw(im, "RGBA")
    vert = H > W
    stats = [("DEFENCE BUDGET", "$895 B", 1.0), ("ACTIVE TROOPS", "1.33 M", .65),
             ("MILITARY AIRCRAFT", "13,000+", 1.0), ("TANKS", "4,640", .8), ("AIRCRAFT CARRIERS", "11", 1.0)]
    if not vert:
        # spotlight
        sp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sp).polygon([(W * .26, 0), (W * .34, 0), (W * .48, H * .9), (W * .08, H * .9)], fill=(255, 240, 200, 38))
        im.alpha_composite(sp.filter(ImageFilter.GaussianBlur(30)))
        paste_ball(im, ball("usa", 250, acc="shades"), W * .28, H * .56)
        d = ImageDraw.Draw(im, "RGBA")
        rank_badge(d, W * .1, H * .17, 95, 1)
        text(d, "UNITED STATES", (W * .28, H * .9), 78, stroke="black")
        px, py, pw = W * .56, H * .2, W * .38
        d.rounded_rectangle([px - 40, py - 110, px + pw + 40, py + 5 * 120 + 30], radius=30, fill=(8, 16, 24, 200), outline=(90, 200, 160, 140), width=3)
        text(d, "POWER INDEX  0.0741", (px, py - 55), 44, fill=GOLD, anchor="lm")
        for i, (l, v, f) in enumerate(stats):
            stat_row(d, px, py + 40 + i * 118, pw, l, v, f, 70, GOLD if i % 2 == 0 else "#5fd1a6")
        bubble(im, "Freedom has a very big budget.", int(W * .2), int(H * .03), 470, (W * .3, H * .3), 38)
    else:
        rank_badge(d, W * .5, H * .1, 100, 1)
        text(d, "UNITED STATES", (W / 2, H * .19), fit(d, "UNITED STATES", 96, W * .9), stroke="black")
        paste_ball(im, ball("usa", 230, acc="shades"), W * .5, H * .38)
        d = ImageDraw.Draw(im, "RGBA")
        px, py, pw = W * .1, H * .56, W * .8
        d.rounded_rectangle([px - 40, py - 70, px + pw + 40, py + 5 * 120 + 10], radius=30, fill=(8, 16, 24, 200), outline=(90, 200, 160, 140), width=3)
        text(d, "POWER INDEX  0.0741", (W / 2, py - 25), 44, fill=GOLD)
        for i, (l, v, f) in enumerate(stats):
            stat_row(d, px, py + 50 + i * 115, pw, l, v, f, 66, GOLD if i % 2 == 0 else "#5fd1a6")
        caption(im, "Number one... the United States", H * .9, 64)
    return im.convert("RGB")


def frame_dialogue(W, H):
    im = bg(W, H, 3)
    vert = H > W
    d = ImageDraw.Draw(im, "RGBA")
    # ground
    gy = H * (.74 if vert else .74)
    d.rectangle([0, gy, W, H], fill=(24, 30, 22, 255))
    d.line([0, gy, W, gy], fill=(90, 200, 160, 120), width=3)
    if not vert:
        paste_ball(im, ball("usa", 190, look=(.5, 0), acc="shades"), W * .26, gy - 190)
        paste_ball(im, ball("rus", 200, look=(-.6, 0), mood="smug", acc="ushanka"), W * .74, gy - 200)
        bubble(im, "Bro, I have eleven aircraft carriers!", int(W * .06), int(H * .08), 480, (W * .25, H * .34), 38)
        bubble(im, "Is me. Russia. I have more tanks than you have hamburgers.", int(W * .55), int(H * .05), 600, (W * .7, H * .32), 38)
        d = ImageDraw.Draw(im, "RGBA")
        rank_badge(d, W * .9, H * .7 - 10, 70, 2)
        caption(im, "Is me. Russia. I have more tanks", H * .9, 70)
    else:
        paste_ball(im, ball("usa", 175, look=(.5, -.2), acc="shades"), W * .26, gy - 175)
        paste_ball(im, ball("rus", 195, look=(-.6, -.2), mood="smug", acc="ushanka"), W * .73, gy - 195)
        bubble(im, "Bro, I have eleven aircraft carriers!", int(W * .05), int(H * .19), int(W * .62), (W * .25, H * .53), 44)
        bubble(im, "Is me. Russia. I have more tanks than you have hamburgers.", int(W * .3), int(H * .33), int(W * .66), (W * .72, H * .5), 44)
        d = ImageDraw.Draw(im, "RGBA")
        text(d, "#2 RUSSIA", (W / 2, H * .1), 110, fill=GOLD, stroke="black")
        caption(im, "I have more tanks", H * .87, 84)
    return im.convert("RGB")


if __name__ == "__main__":
    import os
    os.makedirs("preview", exist_ok=True)
    for name, fn in [("1_title", frame_title), ("2_rank1_usa", frame_rank1), ("3_dialogue", frame_dialogue)]:
        fn(1920, 1080).save(f"preview/{name}_16x9.png")
        fn(1080, 1920).save(f"preview/{name}_9x16.png")
        print(name)
