"""Countryball drawing library (procedural flags, eyes, accessories) using PIL."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageChops

SS = 4  # supersampling factor for ball rendering


def star_pts(cx, cy, r, rot=-90, inner=0.382):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 36)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


# ---------------- flags (drawn into a WxH image) ----------------
ALIAS = {"gbrw": "gbr", "gerw": "ger", "ott": "tur", "fraw": "fra", "usaw": "usa"}


def flag(code, W, H):
    code = ALIAS.get(code, code)
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    if code == "usa":
        for i in range(13):
            d.rectangle([0, i * H / 13, W, (i + 1) * H / 13], fill="#B22234" if i % 2 == 0 else "white")
        cw, ch = W * 0.46, H * 7 / 13
        d.rectangle([0, 0, cw, ch], fill="#3C3B6E")
        for r in range(5):
            for c in range(6):
                d.polygon(star_pts(cw * (c + .55) / 6.3, ch * (r + .5) / 5, ch * .075), fill="white")
    elif code == "rus":
        for i, c in enumerate(["white", "#0039A6", "#D52B1E"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "chn":
        d.rectangle([0, 0, W, H], fill="#DE2910")
        d.polygon(star_pts(W * .27, H * .3, H * .17), fill="#FFDE00")
        for (x, y, a) in [(.45, .12, 30), (.53, .22, 10), (.53, .37, -10), (.45, .47, -30)]:
            d.polygon(star_pts(W * x, H * y, H * .055, rot=-90 + a), fill="#FFDE00")
    elif code == "ind":
        for i, c in enumerate(["#FF9933", "white", "#138808"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
        cx, cy, r = W / 2, H / 2, H * .14
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline="#000080", width=max(2, int(H * .018)))
        for k in range(24):
            a = math.radians(k * 15)
            d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)], fill="#000080", width=max(1, int(H * .007)))
        d.ellipse([cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2], fill="#000080")
    elif code == "kor":
        cx, cy, r = W / 2, H / 2, H * .25
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180 + 33.7, 33.7, fill="#CD2E3A")
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 33.7, 180 + 33.7, fill="#0047A0")
        ox, oy = r / 2 * math.cos(math.radians(33.7)), r / 2 * math.sin(math.radians(33.7))
        rr = r / 2
        d.ellipse([cx - ox - rr, cy - oy - rr, cx - ox + rr, cy - oy + rr], fill="#CD2E3A")
        d.ellipse([cx + ox - rr, cy + oy - rr, cx + ox + rr, cy + oy + rr], fill="#0047A0")
        # trigrams
        bw, bh, gap = H * .16, H * .03, H * .02
        for (tx, ty, ang, pat) in [(.25, .25, 56.3, "111"), (.75, .75, 56.3, "000"), (.75, .25, -56.3, "010"), (.25, .75, -56.3, "101")]:
            layer = Image.new("L", (W, H), 0)
            ld = ImageDraw.Draw(layer)
            for j, b in enumerate(pat):
                y0 = H / 2 - 1.5 * bh - gap + j * (bh + gap)
                if b == "1":
                    ld.rectangle([W / 2 - bw / 2, y0, W / 2 + bw / 2, y0 + bh], fill=255)
                else:
                    ld.rectangle([W / 2 - bw / 2, y0, W / 2 - gap / 2, y0 + bh], fill=255)
                    ld.rectangle([W / 2 + gap / 2, y0, W / 2 + bw / 2, y0 + bh], fill=255)
            layer = layer.rotate(ang, center=(W / 2, H / 2), resample=Image.BICUBIC)
            layer = ImageChops.offset(layer, int(W * (tx - .5)), int(H * (ty - .5)))
            im.paste("black", (0, 0), layer)
    elif code == "fra":
        for i, c in enumerate(["#0055A4", "white", "#EF4135"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "jpn":
        r = H * .22
        d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill="#BC002D")
    elif code == "gbr":
        d.rectangle([0, 0, W, H], fill="#012169")
        t = H * .2
        d.line([0, 0, W, H], fill="white", width=int(t)); d.line([0, H, W, 0], fill="white", width=int(t))
        # thin red saltire (offset)
        rt = int(t * .35)
        d.line([0, -rt * .4, W / 2, H / 2 - rt * .4], fill="#C8102E", width=rt)
        d.line([W / 2, H / 2 + rt * .4, W, H + rt * .4], fill="#C8102E", width=rt)
        d.line([W / 2 + rt * .4, H / 2, W + rt * .4, 0], fill="#C8102E", width=rt)
        d.line([-rt * .4, H, W / 2 - rt * .4, H / 2], fill="#C8102E", width=rt)
        d.rectangle([W / 2 - H / 6, 0, W / 2 + H / 6, H], fill="white"); d.rectangle([0, H / 3, W, 2 * H / 3], fill="white")
        d.rectangle([W / 2 - H / 10, 0, W / 2 + H / 10, H], fill="#C8102E"); d.rectangle([0, H * .4, W, H * .6], fill="#C8102E")
    elif code == "tur":
        d.rectangle([0, 0, W, H], fill="#E30A17")
        cx, cy, r = W * .42, H / 2, H * .25
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white")
        r2, c2 = r * .8, cx + r * .25
        d.ellipse([c2 - r2, cy - r2, c2 + r2, cy + r2], fill="#E30A17")
        d.polygon(star_pts(cx + r * 1.05, cy, H * .1, rot=180), fill="white")
    elif code == "ita":
        for i, c in enumerate(["#009246", "white", "#CE2B37"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "pak":
        d.rectangle([0, 0, W, H], fill="#01411C")
        d.rectangle([0, 0, W * .25, H], fill="white")
        cx, cy, r = W * .62, H / 2, H * .3
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white")
        r2 = r * .85
        d.ellipse([cx + r * .2 - r2, cy - r * .2 - r2, cx + r * .2 + r2, cy - r * .2 + r2], fill="#01411C")
        d.polygon(star_pts(cx + r * .45, cy - r * .45, H * .1, rot=-90 + 45), fill="white")
    elif code == "deu":
        for i, c in enumerate(["#000000", "#DD0000", "#FFCE00"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "aus":
        d.rectangle([0, 0, W, H], fill="#012169")
        uj = flag("gbr", int(W / 2), int(H / 2)); im.paste(uj, (0, 0))
        def st7(cx, cy, r, inner=.45):
            return [(cx + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(-90 + i * 180 / 7)), cy + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(-90 + i * 180 / 7))) for i in range(14)]
        d.polygon(st7(W * .25, H * .75, H * .15), fill="white")
        for (x, y, r) in [(.75, .83, .075), (.62, .47, .075), (.75, .2, .075), (.87, .4, .075)]:
            d.polygon(st7(W * x, H * y, H * r), fill="white")
        d.polygon(star_pts(W * .81, H * .55, H * .045), fill="white")
    elif code == "phl":
        d.rectangle([0, 0, W, H / 2], fill="#0038A8"); d.rectangle([0, H / 2, W, H], fill="#CE1126")
        d.polygon([(0, 0), (W * .43, H / 2), (0, H)], fill="white")
        cx, cy, r = W * .15, H / 2, H * .085
        for k in range(8):
            a = math.radians(k * 45)
            d.polygon([(cx + math.cos(a - .18) * r * 1.2, cy + math.sin(a - .18) * r * 1.2), (cx + math.cos(a) * r * 2.3, cy + math.sin(a) * r * 2.3), (cx + math.cos(a + .18) * r * 1.2, cy + math.sin(a + .18) * r * 1.2)], fill="#FCD116")
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#FCD116")
        for (x, y) in [(.05, .1), (.05, .9), (.36, .5)]:
            d.polygon(star_pts(W * x, H * y, H * .05), fill="#FCD116")
    elif code == "bra":
        d.rectangle([0, 0, W, H], fill="#009C3B")
        d.polygon([(W * .08, H / 2), (W / 2, H * .08), (W * .92, H / 2), (W / 2, H * .92)], fill="#FFDF00")
        r = H * .25; d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill="#002776")
        d.arc([W / 2 - r * 1.9, H / 2 - r * .5, W / 2 + r * 1.5, H / 2 + r * 2.8], 228, 300, fill="white", width=max(2, int(H * .04)))
        for (x, y) in [(.45, .58), (.52, .64), (.56, .55), (.48, .68), (.6, .62)]:
            d.polygon(star_pts(W * x, H * y, H * .02), fill="white")
    elif code == "lie":
        d.rectangle([0, 0, W, H / 2], fill="#002B7F"); d.rectangle([0, H / 2, W, H], fill="#CE1126")
        cx, cy, s = W * .24, H * .24, H * .14
        d.polygon([(cx - s, cy + s * .5), (cx - s, cy - s * .4), (cx - s * .5, cy), (cx, cy - s * .7), (cx + s * .5, cy), (cx + s, cy - s * .4), (cx + s, cy + s * .5)], fill="#FFD83D")
    elif code == "lux":
        for i, c in enumerate(["#EF3340", "white", "#00A3E0"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "irl":
        for i, c in enumerate(["#169B62", "white", "#FF883E"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "che":
        d.rectangle([0, 0, W, H], fill="#DA291C"); a, b = H * .1, H * .32
        d.rectangle([W / 2 - a, H / 2 - b, W / 2 + a, H / 2 + b], fill="white"); d.rectangle([W / 2 - b, H / 2 - a, W / 2 + b, H / 2 + a], fill="white")
    elif code in ("nor", "isl"):
        bg, c1, c2 = ("#BA0C2F", "white", "#00205B") if code == "nor" else ("#02529C", "white", "#DC1E35")
        d.rectangle([0, 0, W, H], fill=bg); x = W * .36
        d.rectangle([x - H * .16, 0, x + H * .16, H], fill=c1); d.rectangle([0, H / 2 - H * .16, W, H / 2 + H * .16], fill=c1)
        d.rectangle([x - H * .08, 0, x + H * .08, H], fill=c2); d.rectangle([0, H / 2 - H * .08, W, H / 2 + H * .08], fill=c2)
    elif code == "sgp":
        d.rectangle([0, 0, W, H / 2], fill="#EF3340"); d.rectangle([0, H / 2, W, H], fill="white")
        cx, cy, r = W * .2, H * .25, H * .16
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white"); d.ellipse([cx - r * .6, cy - r * 1.05, cx + r * 1.4, cy + r * .95], fill="#EF3340")
        for k in range(5):
            a = math.radians(-90 + k * 72); d.polygon(star_pts(cx + r * .9 + math.cos(a) * r * .55, cy + math.sin(a) * r * .55, r * .17), fill="white")
    elif code == "auh":
        d.rectangle([0, 0, W / 2, H], fill="white"); d.rectangle([0, 0, W / 2, H / 3], fill="#C8102E"); d.rectangle([0, 2 * H / 3, W / 2, H], fill="#C8102E")
        d.rectangle([W / 2, 0, W, H / 3], fill="#C8102E"); d.rectangle([W / 2, H / 3, W, 2 * H / 3], fill="white"); d.rectangle([W / 2, 2 * H / 3, W, H], fill="#477050")
        d.line([W / 2, 0, W / 2, H], fill="#222", width=max(2, int(W * .006)))
    elif code == "rue":
        for i, c in enumerate(["#111111", "#F6C400", "white"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "ger":
        for i, c in enumerate(["#111111", "white", "#DD0000"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "srb":
        for i, c in enumerate(["#C6363C", "#0C4076", "white"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "bel":
        for i, c in enumerate(["#111111", "#FDDA24", "#EF3340"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "bgr":
        for i, c in enumerate(["white", "#00966E", "#D62612"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "rou":
        for i, c in enumerate(["#002B7F", "#FCD116", "#CE1126"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "mex":
        for i, c in enumerate(["#006847", "white", "#CE1126"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
        r = H * .14; d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill="#8C5A2B"); d.arc([W / 2 - r * 1.2, H / 2 - r * .6, W / 2 + r * 1.2, H / 2 + r * 1.5], 20, 160, fill="#006847", width=max(2, int(H * .03)))
    elif code == "sov":
        d.rectangle([0, 0, W, H], fill="#C8102E")
        d.polygon(star_pts(W * .22, H * .25, H * .1), fill="#FFD700")
    elif code == "raj":
        d.rectangle([0, 0, W, H], fill="#C8102E")
        uj = flag("gbr", int(W / 2), int(H / 2)); im.paste(uj, (0, 0))
        cx, cy, r = W * .74, H * .55, H * .2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#0b2a6b", outline="#d4af37", width=max(2, int(H * .02)))
        d.polygon(star_pts(cx, cy, r * .7), fill="#ffffff")
    elif code == "unb":
        d.rectangle([0, 0, W, H], fill="#4B92DB")
        cx, cy, r = W / 2, H / 2, H * .28
        for k in (1, .66, .33):
            d.ellipse([cx - r * k, cy - r * k, cx + r * k, cy + r * k], outline="white", width=max(2, int(H * .018)))
        d.line([cx - r, cy, cx + r, cy], fill="white", width=max(2, int(H * .015))); d.line([cx, cy - r, cx, cy + r], fill="white", width=max(2, int(H * .015)))
        d.arc([cx - r * 1.35, cy - r * 1.35, cx + r * 1.35, cy + r * 1.35], 30, 150, fill="white", width=max(3, int(H * .03)))
    elif code == "bgd":
        d.rectangle([0, 0, W, H], fill="#006A4E")
        r = H * .3; cx = W * .45; d.ellipse([cx - r, H / 2 - r, cx + r, H / 2 + r], fill="#F42A41")
    elif code == "grc":
        for i in range(9):
            d.rectangle([0, i * H / 9, W, (i + 1) * H / 9], fill="#0D5EAF" if i % 2 == 0 else "white")
        d.rectangle([0, 0, H * 5 / 9, H * 5 / 9], fill="#0D5EAF"); d.rectangle([H * 2 / 9, 0, H * 3 / 9, H * 5 / 9], fill="white"); d.rectangle([0, H * 2 / 9, H * 5 / 9, H * 3 / 9], fill="white")
    elif code == "esp":
        d.rectangle([0, 0, W, H], fill="#AA151B"); d.rectangle([0, H / 4, W, H * 3 / 4], fill="#F1BF00")
    elif code == "brg":
        d.rectangle([0, 0, W, H], fill="#7a2414"); d.rectangle([0, H * .7, W, H * .84], fill="#d9a441"); d.rectangle([0, H * .84, W, H], fill="#1a0d06")
        for i in range(18):
            x0 = (i + .5) * W / 18; d.polygon([(x0, H * .72), (x0 + W * .022, H * .77), (x0, H * .82), (x0 - W * .022, H * .77)], fill="#1a0d06")
        d.rectangle([0, H * .9, W, H * .92], fill="#d9a441")
    elif code == "rom":
        d.rectangle([0, 0, W, H], fill="#7a0a14"); d.rectangle([0, H * .9, W, H], fill="#d9a441")
        from PIL import ImageFont
        f = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', int(H * .16))
        d.text((W / 2, H * .76), "SPQR", font=f, fill="#f2c94c", anchor="mm")
    elif code == "per":
        for i, c in enumerate(["#D91023", "white", "#D91023"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "nga":
        for i, c in enumerate(["#008751", "white", "#008751"]):
            d.rectangle([i * W / 3, 0, (i + 1) * W / 3, H], fill=c)
    elif code == "egy":
        for i, c in enumerate(["#CE1126", "white", "#000000"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
        cx, cy, s = W / 2, H / 2, H * .13
        gold, dk = "#C09300", "#7a5c00"
        d.polygon([(cx - s * 1.6, cy - s * .55), (cx - s * .45, cy - s * .2), (cx - s * .5, cy + s * .25), (cx - s * 1.25, cy + s * .05)], fill=gold, outline=dk)
        d.polygon([(cx + s * 1.6, cy - s * .55), (cx + s * .45, cy - s * .2), (cx + s * .5, cy + s * .25), (cx + s * 1.25, cy + s * .05)], fill=gold, outline=dk)
        d.ellipse([cx - s * .25, cy - s * 1.0, cx + s * .25, cy - s * .55], fill=gold, outline=dk)
        d.polygon([(cx - s * .5, cy - s * .55), (cx + s * .5, cy - s * .55), (cx + s * .42, cy + s * .55), (cx, cy + s * .8), (cx - s * .42, cy + s * .55)], fill=gold, outline=dk)
        d.rectangle([cx - s * .28, cy - s * .35, cx + s * .28, cy + s * .35], fill="white", outline=dk)
        d.rectangle([cx - s * .28, cy - s * .05, cx + s * .28, cy + s * .35], fill="#CE1126")
        d.rectangle([cx - s * .6, cy + s * .8, cx + s * .6, cy + s * 1.0], fill=gold, outline=dk)
    elif code == "zaf":
        d.rectangle([0, 0, W, H / 2], fill="#E03C31")
        d.rectangle([0, H / 2, W, H], fill="#001489")
        b = H * .2  # half-width of the white-bordered green band
        cxm = W * .45
        d.polygon([(0, -b * .2), (cxm - b * .55 + b * 2.0, H / 2 - b), (W, H / 2 - b), (W, H / 2 + b), (cxm - b * .55 + b * 2.0, H / 2 + b), (0, H + b * .2), (0, H - b * .2 - b * 1.4), (0, b * 1.4)], fill="white")
        g = b * .6
        d.polygon([(0, -g * .9), (cxm + g * 1.1, H / 2 - g), (W, H / 2 - g), (W, H / 2 + g), (cxm + g * 1.1, H / 2 + g), (0, H + g * .9), (0, H - g * 1.0), (cxm - g * 1.5, H / 2), (0, g * 1.0)], fill="#007749")
        d.polygon([(0, H * .16), (W * .34, H / 2), (0, H * .84)], fill="#FFB81C")
        d.polygon([(0, H * .23), (W * .28, H / 2), (0, H * .77)], fill="black")
    elif code == "ken":
        for i, c in enumerate(["#000000", "#BB0000", "#006600"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
        d.rectangle([0, H / 3 - H * .03, W, H / 3 + H * .03], fill="white")
        d.rectangle([0, 2 * H / 3 - H * .03, W, 2 * H / 3 + H * .03], fill="white")
        cx, cy = W / 2, H / 2
        lw = max(2, int(H * .012))
        for sgn in (-1, 1):
            d.line([cx - sgn * H * .17, cy - H * .36, cx + sgn * H * .17, cy + H * .36], fill="white", width=lw * 2)
        d.ellipse([cx - H * .12, cy - H * .34, cx + H * .12, cy + H * .34], fill="#BB0000", outline="black", width=lw)
        d.chord([cx - H * .12, cy - H * .34, cx + H * .12, cy + H * .34], 100, 260, fill="black")
        d.chord([cx - H * .12, cy - H * .34, cx + H * .12, cy + H * .34], -80, 80, fill="black")
        d.ellipse([cx - H * .03, cy - H * .07, cx + H * .03, cy + H * .07], fill="white")
    elif code == "can":
        d.rectangle([0, 0, W, H], fill="white")
        d.rectangle([0, 0, W / 4, H], fill="#D80621"); d.rectangle([W * 3 / 4, 0, W, H], fill="#D80621")
        cx, cy, k = W / 2, H * .53, H / 100
        leaf = [(0, -42), (-7, -28), (-14, -31), (-10, -8), (-22, -20), (-26, -13), (-38, -15), (-33, -2), (-38, 1), (-18, 14), (-21, 22), (-2, 19), (-2, 38), (2, 38), (2, 19), (21, 22), (18, 14), (38, 1), (33, -2), (38, -15), (26, -13), (22, -20), (10, -8), (14, -31), (7, -28)]
        d.polygon([(cx + x * k, cy + y * k) for x, y in leaf], fill="#D80621")
    elif code == "jam":
        d.rectangle([0, 0, W, H], fill="#009B3A")
        d.polygon([(0, 0), (W / 2, H / 2), (0, H)], fill="black"); d.polygon([(W, 0), (W / 2, H / 2), (W, H)], fill="black")
        b = H * .1
        d.polygon([(0, 0), (b * 1.2, 0), (W, H - b * .8), (W, H), (W - b * 1.2, H), (0, b * .8)], fill="#FED100")
        d.polygon([(W, 0), (W, b * .8), (b * 1.2, H), (0, H), (0, H - b * .8), (W - b * 1.2, 0)], fill="#FED100")
    elif code == "chl":
        d.rectangle([0, 0, W, H / 2], fill="white"); d.rectangle([0, H / 2, W, H], fill="#D52B1E"); d.rectangle([0, 0, H / 2, H / 2], fill="#0039A6")
        d.polygon(star_pts(H / 4, H / 4, H * .12), fill="white")
    elif code in ("irn", "irp"):
        d.rectangle([0, 0, W, H / 3], fill="#239F40"); d.rectangle([0, H / 3, W, 2 * H / 3], fill="white"); d.rectangle([0, 2 * H / 3, W, H], fill="#DA0000")
        if code == "irn":
            for i in range(11):
                x0 = W * (.03 + i * .09)
                for yy in (H / 3 - H * .035, 2 * H / 3 + H * .01):
                    d.rectangle([x0, yy, x0 + W * .05, yy + H * .025], fill="white"); d.rectangle([x0 + W * .02, yy - H * .015 if yy < H / 2 else yy, x0 + W * .028, yy + H * .04], fill="white")
            cx, cy, r = W / 2, H / 2, H * .12
            d.arc([cx - r, cy - r, cx + r, cy + r], 120, 420, fill="#DA0000", width=max(2, int(H * .03)))
            d.arc([cx - r * .6, cy - r * .9, cx + r * .6, cy + r * .9], 100, 440, fill="#DA0000", width=max(2, int(H * .022)))
            d.rectangle([cx - H * .012, cy - r * 1.05, cx + H * .012, cy + r * .9], fill="#DA0000")
        else:
            cx, cy = W / 2, H / 2; r = H * .07
            for k in range(16):
                a_ = math.radians(k * 22.5); d.line([cx + W * .06 + math.cos(a_) * r, cy - H * .08 + math.sin(a_) * r, cx + W * .06 + math.cos(a_) * r * 1.6, cy - H * .08 + math.sin(a_) * r * 1.6], fill="#e8a317", width=max(2, int(H * .012)))
            d.ellipse([cx + W * .06 - r, cy - H * .08 - r, cx + W * .06 + r, cy - H * .08 + r], fill="#f2b31a")
            d.polygon([(cx - W * .12, cy + H * .1), (cx - W * .1, cy - H * .02), (cx + W * .02, cy - H * .02), (cx + W * .05, cy - H * .07), (cx + W * .09, cy - H * .02), (cx + W * .09, cy + H * .1), (cx + W * .06, cy + H * .1), (cx + W * .05, cy + H * .04), (cx - W * .08, cy + H * .04), (cx - W * .09, cy + H * .1)], fill="#c8901a")
            d.line([cx - W * .11, cy - H * .12, cx - W * .1, cy + H * .02], fill="#888", width=max(2, int(H * .015)))
    elif code == "irq":
        d.rectangle([0, 0, W, H / 3], fill="#CE1126"); d.rectangle([0, H / 3, W, 2 * H / 3], fill="white"); d.rectangle([0, 2 * H / 3, W, H], fill="black")
        for i, (x, w_) in enumerate([(.3, .08), (.42, .05), (.5, .1), (.64, .06)]):
            d.rectangle([W * x, H * .44, W * (x + w_), H * .48], fill="#007A3D"); d.rectangle([W * (x + w_ * .5), H * .38, W * (x + w_ * .5) + H * .03, H * .48], fill="#007A3D")
    elif code == "aut":
        for i, c in enumerate(["#ED2939", "white", "#ED2939"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code == "abo":
        d.rectangle([0, 0, W, H / 2], fill="#000000"); d.rectangle([0, H / 2, W, H], fill="#CC0000")
        r = H * .25; d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill="#FFD200")
    elif code == "nldo":
        for i, c in enumerate(["#FF7F00", "white", "#1F3A93"]):
            d.rectangle([0, i * H / 3, W, (i + 1) * H / 3], fill=c)
    elif code in ("nzl", "fji", "tuv"):
        bg = {"nzl": "#012169", "fji": "#68BFE5", "tuv": "#00B9F2"}[code]
        d.rectangle([0, 0, W, H], fill=bg); im.paste(flag("gbr", int(W / 2), int(H / 2)), (0, 0))
        if code == "nzl":
            for (x, y, r) in [(.75, .25, .07), (.66, .45, .065), (.86, .41, .055), (.75, .78, .08)]:
                d.polygon(star_pts(W * x, H * y, H * r * 1.25), fill="white"); d.polygon(star_pts(W * x, H * y, H * r), fill="#C8102E")
        elif code == "fji":
            x0, y0, w, h = W * .62, H * .28, W * .26, H * .5
            d.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h * .6), (x0 + w / 2, y0 + h), (x0, y0 + h * .6)], fill="white", outline="#333")
            d.rectangle([x0, y0, x0 + w, y0 + h * .18], fill="#C8102E"); d.rectangle([x0 + w * .45, y0, x0 + w * .55, y0 + h * .9], fill="#C8102E"); d.rectangle([x0, y0 + h * .45, x0 + w, y0 + h * .53], fill="#C8102E")
        else:
            for (x, y) in [(.58, .72), (.66, .55), (.7, .82), (.78, .4), (.8, .62), (.86, .22), (.9, .48), (.92, .74), (.95, .3)]:
                d.polygon(star_pts(W * x, H * y, H * .055), fill="#FCD116")
    elif code == "hwi":
        for i in range(8):
            d.rectangle([0, i * H / 8, W, (i + 1) * H / 8], fill=["white", "#C8102E", "#012169"][i % 3])
        im.paste(flag("gbr", int(W * .42), int(H / 2)), (0, 0))
    elif code == "tsi":
        d.rectangle([0, 0, W, H], fill="#0033A0"); d.rectangle([0, 0, W, H * .2], fill="#00843D"); d.rectangle([0, H * .8, W, H], fill="#00843D")
        d.rectangle([0, H * .2 - 6, W, H * .2 + 6], fill="black"); d.rectangle([0, H * .8 - 6, W, H * .8 + 6], fill="black")
        cx, cy = W / 2, H * .45
        d.chord([cx - H * .2, cy - H * .14, cx + H * .2, cy + H * .14], 180, 360, fill="white"); d.polygon(star_pts(cx, H * .62, H * .09, rot=-90), fill="white")
    return im


# ---------------- eyes ----------------
def draw_eyes(d, R, cx, cy, look=(0, 0), mood="normal", scale=1.0, lw=None):
    """Classic countryball eyes: white ovals with black outline, no pupils."""
    lw = lw or max(2, int(R * .045))
    ew, eh = R * .2 * scale, R * .27 * scale
    sep = R * .3
    lx, ly = look
    for side in (-1, 1):
        ex = cx + side * sep + lx * R * .25
        ey = cy - R * .08 + ly * R * .2
        box = [ex - ew, ey - eh, ex + ew, ey + eh]
        if mood == "happy":  # ^ ^ arcs
            d.arc([ex - ew, ey - eh * .5, ex + ew, ey + eh * 1.2], 200, 340, fill="black", width=lw * 2)
            continue
        if mood == "closed":
            d.line([ex - ew, ey, ex + ew, ey], fill="black", width=lw * 2)
            continue
        d.ellipse(box, fill="white", outline="black", width=lw)
        if mood in ("angry", "smug", "sad"):
            # lid cut: polygon covering the top part of the eye, drawn in "lid" mode later
            pass
    return ew, eh, sep


def lid(ball_img, R, cx, cy, look, mood, scale, flagimg):
    """Cover the upper part of eyes with flag colour to make angry/smug/sad lids."""
    if mood not in ("angry", "smug", "sad"):
        return
    d = ImageDraw.Draw(ball_img)
    lw = max(2, int(R * .045))
    ew, eh, sep = R * .2 * scale, R * .27 * scale, R * .3
    lx, ly = look
    mask = Image.new("L", ball_img.size, 0)
    md = ImageDraw.Draw(mask)
    lines = []
    for side in (-1, 1):
        ex = cx + side * sep + lx * R * .25
        ey = cy - R * .08 + ly * R * .2
        if mood == "angry":   # slanted down toward center
            a = (ex - side * ew * 1.3, ey - eh * 1.2); b = (ex + side * ew * 1.3, ey - eh * 1.2)
            p_in = (ex - side * ew * 1.3, ey - eh * .05); p_out = (ex + side * ew * 1.3, ey - eh * .75)
            poly = [a, b, p_out, p_in]
            lines.append((p_in, p_out))
        elif mood == "sad":
            a = (ex - side * ew * 1.3, ey - eh * 1.2); b = (ex + side * ew * 1.3, ey - eh * 1.2)
            p_in = (ex - side * ew * 1.3, ey - eh * .75); p_out = (ex + side * ew * 1.3, ey - eh * .05)
            poly = [a, b, p_out, p_in]
            lines.append((p_in, p_out))
        else:  # smug: flat half-lid
            poly = [(ex - ew * 1.3, ey - eh * 1.2), (ex + ew * 1.3, ey - eh * 1.2), (ex + ew * 1.3, ey - eh * .15), (ex - ew * 1.3, ey - eh * .15)]
            lines.append(((ex - ew * 1.05, ey - eh * .15), (ex + ew * 1.05, ey - eh * .15)))
        md.polygon(poly, fill=255)
        # restrict to eye ellipse + outline
        em = Image.new("L", ball_img.size, 0)
        ImageDraw.Draw(em).ellipse([ex - ew - lw, ey - eh - lw, ex + ew + lw, ey + eh + lw], fill=255)
        mask = ImageChops.multiply(mask, ImageChops.lighter(em, Image.new("L", ball_img.size, 0))) if False else mask
    # apply: paste the flag over the eye where mask & eye-region
    eye_region = Image.new("L", ball_img.size, 0)
    erd = ImageDraw.Draw(eye_region)
    for side in (-1, 1):
        ex = cx + side * sep + lx * R * .25
        ey = cy - R * .08 + ly * R * .2
        erd.ellipse([ex - ew - lw, ey - eh - lw, ex + ew + lw, ey + eh + lw], fill=255)
    m = ImageChops.multiply(mask, eye_region)
    ball_img.paste(flagimg, (0, 0), m)
    for (p, q) in lines:
        # clip line to eye width visually by drawing then it's fine
        d.line([p, q], fill="black", width=lw)


# ---------------- accessories ----------------
def accessory(d, img, kind, R, cx, cy, look=(0, 0)):
    lw = max(2, int(R * .045))
    lx = look[0] * R * .25
    if kind == "shades":
        y = cy - R * .1
        for side in (-1, 1):
            ex = cx + side * R * .3 + lx
            d.polygon([(ex - R * .24, y - R * .14), (ex + R * .24, y - R * .14), (ex + R * .18, y + R * .14), (ex - R * .18, y + R * .14)], fill="#111", outline="black")
            d.line([(ex - R * .15, y - R * .08), (ex - R * .05, y - R * .08)], fill="#666", width=lw)
        d.line([(cx - R * .08 + lx, y - R * .1), (cx + R * .08 + lx, y - R * .1)], fill="#111", width=lw * 2)
    elif kind == "ushanka":
        top = cy - R * 1.15
        d.rounded_rectangle([cx - R * .85, top, cx + R * .85, cy - R * .55], radius=int(R * .3), fill="#5a4636", outline="black", width=lw)
        d.rounded_rectangle([cx - R * .92, cy - R * .72, cx + R * .92, cy - R * .48], radius=int(R * .12), fill="#3e2f24", outline="black", width=lw)
        d.polygon(star_pts(cx, top + R * .3, R * .14), fill="#D52B1E", outline="black")
    elif kind == "tophat":
        d.rectangle([cx - R * .45, cy - R * 1.55, cx + R * .45, cy - R * .8], fill="#111", outline="black", width=lw)
        d.rectangle([cx - R * .45, cy - R * 1.0, cx + R * .45, cy - R * .88], fill="#8b0000")
        d.ellipse([cx - R * .75, cy - R * .92, cx + R * .75, cy - R * .72], fill="#111", outline="black", width=lw)
        # monocle
        ex, ey = cx + R * .3 + lx, cy - R * .08
        d.ellipse([ex - R * .25, ey - R * .3, ex + R * .25, ey + R * .3], outline="#c9a227", width=lw)
        d.line([ex + R * .2, ey + R * .25, ex + R * .35, ey + R * .8], fill="#c9a227", width=max(1, lw // 2))
    elif kind == "beret":
        d.ellipse([cx - R * .8, cy - R * 1.15, cx + R * .6, cy - R * .7], fill="#1b1b1b", outline="black", width=lw)
        d.line([cx - R * .1, cy - R * 1.15, cx - R * .05, cy - R * 1.28], fill="#1b1b1b", width=lw * 2)
    elif kind == "fez":
        d.polygon([(cx - R * .38, cy - R * .88), (cx + R * .38, cy - R * .88), (cx + R * .3, cy - R * 1.45), (cx - R * .3, cy - R * 1.45)], fill="#b5121b", outline="black")
        d.line([cx, cy - R * 1.45, cx + R * .45, cy - R * 1.15], fill="black", width=lw)
        d.ellipse([cx + R * .38, cy - R * 1.2, cx + R * .52, cy - R * 1.02], fill="black")
    elif kind == "helmet":
        d.chord([cx - R * .95, cy - R * 1.25, cx + R * .95, cy - R * .2], 180, 360, fill="#4b5320", outline="black", width=lw)
        d.rectangle([cx - R * 1.0, cy - R * .78, cx + R * 1.0, cy - R * .68], fill="#3a4118", outline="black", width=max(1, lw // 2))
    elif kind == "headband":
        d.rectangle([cx - R * .97, cy - R * .62, cx + R * .97, cy - R * .44], fill="white", outline="black", width=max(1, lw // 2))
        d.ellipse([cx - R * .08, cy - R * .6, cx + R * .08, cy - R * .46], fill="#BC002D")
    elif kind == "putong":
        d.rectangle([cx - R * .97, cy - R * .66, cx + R * .97, cy - R * .46], fill="#c8202a", outline="black", width=max(1, lw // 2))
        d.line([cx - R * .95, cy - R * .56, cx + R * .95, cy - R * .56], fill="#f0c040", width=max(2, int(R * .03)))
        d.polygon([(cx + R * .9, cy - R * .6), (cx + R * 1.25, cy - R * .82), (cx + R * 1.18, cy - R * .5)], fill="#c8202a", outline="black")
        d.polygon([(cx + R * .9, cy - R * .52), (cx + R * 1.3, cy - R * .42), (cx + R * 1.1, cy - R * .28)], fill="#c8202a", outline="black")
    elif kind == "chef":
        d.ellipse([cx - R * .55, cy - R * 1.45, cx + R * .55, cy - R * .85], fill="white", outline="black", width=lw)
        d.rectangle([cx - R * .42, cy - R * 1.0, cx + R * .42, cy - R * .78], fill="white", outline="black", width=lw)
    elif kind == "bushhat":
        d.ellipse([cx - R * 1.15, cy - R * .92, cx + R * 1.15, cy - R * .62], fill="#7a5a3a", outline="black", width=lw)
        d.chord([cx - R * .62, cy - R * 1.35, cx + R * .62, cy - R * .6], 180, 360, fill="#8b6b48", outline="black", width=lw)
        d.rectangle([cx - R * .62, cy - R * .9, cx + R * .62, cy - R * .8], fill="#4a3424")
        for k in range(5):
            x = cx - R * .9 + k * R * .45; y0 = cy - R * .72
            d.line([x, y0, x, y0 + R * .28], fill="#333", width=max(1, lw // 2)); d.ellipse([x - R * .04, y0 + R * .26, x + R * .04, y0 + R * .36], fill="#c9a26b", outline="black")
    elif kind == "laurel":
        for sd in (-1, 1):
            for k in range(6):
                ang = math.radians(196 + k * 13) if sd < 0 else math.radians(344 - k * 13)
                lx, ly = cx + math.cos(ang) * R * 1.02, cy + math.sin(ang) * R * 1.02
                rot = ang + (math.pi / 2 if sd < 0 else -math.pi / 2)
                pts = [(lx + math.cos(rot) * R * .2 * u - math.sin(rot) * R * .08 * v, ly + math.sin(rot) * R * .2 * u + math.cos(rot) * R * .08 * v) for u, v in [(-1, 0), (0, 1), (1, 0), (0, -1)]]
                d.polygon(pts, fill="#6f9a2a" if k % 2 else "#8fb83a", outline="black")
    elif kind == "crown":
        y = cy - R * .82
        d.polygon([(cx - R * .5, y), (cx - R * .55, y - R * .45), (cx - R * .25, y - R * .2), (cx, y - R * .55), (cx + R * .25, y - R * .2), (cx + R * .55, y - R * .45), (cx + R * .5, y)], fill="#FFD83D", outline="black")
        for x in (-.55, 0, .55):
            d.ellipse([cx + R * x - R * .07, y - R * (.55 if x == 0 else .45) - R * .07, cx + R * x + R * .07, y - R * (.55 if x == 0 else .45) + R * .07], fill="#E8392B", outline="black")
    elif kind == "pickelhaube":
        d.chord([cx - R * .78, cy - R * 1.2, cx + R * .78, cy - R * .38], 180, 360, fill="#1b1b1b", outline="black", width=lw)
        d.rectangle([cx - R * .86, cy - R * .82, cx + R * .86, cy - R * .72], fill="#111")
        d.polygon([(cx - R * .1, cy - R * 1.18), (cx, cy - R * 1.62), (cx + R * .1, cy - R * 1.18)], fill="#d4af37", outline="black")
        d.ellipse([cx - R * .16, cy - R * 1.05, cx + R * .16, cy - R * .86], fill="#d4af37", outline="black")
    elif kind == "stahlhelm":
        d.chord([cx - R * .9, cy - R * 1.22, cx + R * .9, cy - R * .2], 180, 360, fill="#5d6648", outline="black", width=lw)
        d.polygon([(cx - R * .9, cy - R * .72), (cx - R * 1.05, cy - R * .45), (cx - R * .8, cy - R * .52)], fill="#5d6648", outline="black")
        d.polygon([(cx + R * .9, cy - R * .72), (cx + R * 1.05, cy - R * .45), (cx + R * .8, cy - R * .52)], fill="#5d6648", outline="black")
    elif kind == "adrian":
        d.chord([cx - R * .8, cy - R * 1.2, cx + R * .8, cy - R * .45], 180, 360, fill="#6f8fb0", outline="black", width=lw)
        d.ellipse([cx - R * 1.0, cy - R * .9, cx + R * 1.0, cy - R * .7], fill="#5c7a99", outline="black", width=lw)
        d.polygon([(cx - R * .5, cy - R * 1.08), (cx, cy - R * 1.32), (cx + R * .5, cy - R * 1.08)], fill="#5c7a99", outline="black")
    elif kind == "brodie":
        d.ellipse([cx - R * 1.15, cy - R * .95, cx + R * 1.15, cy - R * .68], fill="#6b6a3c", outline="black", width=lw)
        d.chord([cx - R * .62, cy - R * 1.28, cx + R * .62, cy - R * .62], 180, 360, fill="#77764a", outline="black", width=lw)
    elif kind == "sombrero":
        d.ellipse([cx - R * 1.35, cy - R * 1.0, cx + R * 1.35, cy - R * .66], fill="#d9a441", outline="black", width=lw)
        d.chord([cx - R * .55, cy - R * 1.6, cx + R * .55, cy - R * .7], 180, 360, fill="#e7b552", outline="black", width=lw)
        d.rectangle([cx - R * .55, cy - R * 1.0, cx + R * .55, cy - R * .9], fill="#b5402b")
    elif kind == "wig":
        for k in range(9):
            a = math.pi * (1.05 + .9 * k / 8)
            x, y = cx + math.cos(a) * R * .92, cy - R * .25 + math.sin(a) * R * .78
            d.ellipse([x - R * .2, y - R * .2, x + R * .2, y + R * .2], fill="#f4f1e8", outline="#9a9488", width=max(1, lw // 2))
        for side in (-1, 1):
            for k in range(4):
                x, y = cx + side * R * 1.0, cy - R * .2 + k * R * .25
                d.ellipse([x - R * .17, y - R * .15, x + R * .17, y + R * .15], fill="#f4f1e8", outline="#9a9488", width=max(1, lw // 2))
    elif kind == "nemes":
        top = cy - R * 1.05
        d.polygon([(cx - R * .95, cy - R * .45), (cx - R * .7, top + R * .05), (cx, top - R * .08), (cx + R * .7, top + R * .05), (cx + R * .95, cy - R * .45), (cx + R * 1.12, cy + R * .25), (cx + R * .86, cy + R * .3), (cx + R * .8, cy - R * .4), (cx - R * .8, cy - R * .4), (cx - R * .86, cy + R * .3), (cx - R * 1.12, cy + R * .25)], fill="#e9c14a", outline="black")
        for k in range(1, 6):
            y = top + k * R * .12
            d.line([cx - R * .8, y, cx + R * .8, y], fill="#1d3f8a", width=max(2, int(R * .045)))
        for sd in (-1, 1):
            for k in range(5):
                y = cy - R * .3 + k * R * .12
                d.line([cx + sd * R * .82, y, cx + sd * R * 1.08, y + R * .02], fill="#1d3f8a", width=max(2, int(R * .04)))
        d.rectangle([cx - R * .82, cy - R * .5, cx + R * .82, cy - R * .4], fill="#c9a227", outline="black")
        d.ellipse([cx - R * .07, top - R * .02, cx + R * .07, top + R * .2], fill="#c9a227", outline="black")
    elif kind == "cap":
        d.chord([cx - R * .8, cy - R * 1.15, cx + R * .8, cy - R * .45], 180, 360, fill="#2d3e2a", outline="black", width=lw)
        d.polygon([(cx + R * .2, cy - R * .8), (cx + R * 1.15, cy - R * .78), (cx + R * 1.05, cy - R * .7), (cx + R * .2, cy - R * .7)], fill="#1f2b1d", outline="black")


def ball(code, R, look=(0, 0), mood="normal", acc=None, squash=1.0, eye_scale=1.0, shading=True):
    """Return an RGBA image of a countryball of radius R (canvas has room for hats)."""
    S = SS
    r = int(R * S)
    pad = int(r * .8)
    Wc, Hc = 2 * r + 2 * pad, 2 * r + 2 * pad
    img = Image.new("RGBA", (Wc, Hc), (0, 0, 0, 0))
    cx, cy = Wc / 2, Hc / 2
    rx, ry = r * (2 - squash) ** .5, r * squash
    # flag sized to ball bbox (slightly wider than tall like real flags)
    fw, fh = int(2 * rx), int(2 * ry)
    f = flag(code, int(fh * 1.5), fh).resize((fw, fh), Image.LANCZOS) if code in ("usa", "gbr", "kor", "chn", "tur", "pak", "aus", "phl", "bra", "lie", "sgp", "nor", "isl", "auh", "mex", "ott", "sov", "raj", "unb", "nzl", "fji", "tuv", "hwi") else flag(code, fw, fh)
    flag_full = Image.new("RGB", (Wc, Hc), "white")
    flag_full.paste(f, (int(cx - rx), int(cy - ry)))
    mask = Image.new("L", (Wc, Hc), 0)
    ImageDraw.Draw(mask).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    img.paste(flag_full, (0, 0), mask)
    if shading:
        sh = Image.new("L", (Wc, Hc), 0)
        sd = ImageDraw.Draw(sh)
        sd.ellipse([cx - rx * .2, cy - ry * .1, cx + rx * 1.4, cy + ry * 1.5], fill=70)
        sh = sh.filter(ImageFilter.GaussianBlur(r * .25))
        sh = ImageChops.multiply(sh, mask)
        img.paste((0, 0, 0, 255), (0, 0), sh)
        hl = Image.new("L", (Wc, Hc), 0)
        ImageDraw.Draw(hl).ellipse([cx - rx * .7, cy - ry * .8, cx - rx * .15, cy - ry * .35], fill=90)
        hl = ImageChops.multiply(hl.filter(ImageFilter.GaussianBlur(r * .08)), mask)
        img.paste((255, 255, 255, 255), (0, 0), hl)
    d = ImageDraw.Draw(img)
    lw = max(2, int(r * .045))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline="black", width=lw)
    if acc != "shades":
        draw_eyes(d, r, cx, cy, look, mood, eye_scale)
        lid(img, r, cx, cy, look, mood, eye_scale, flag_full)
    if acc:
        accessory(ImageDraw.Draw(img), img, acc, r, cx, cy, look)
    out = img.resize((Wc // S, Hc // S), Image.LANCZOS)
    return out


def paste_ball(canvas, b, x, y, shadow=True):
    """Paste ball centred at (x, y) with soft ground shadow."""
    w, h = b.size
    R = w / 2 / 1.8  # inverse of pad math (pad = .8 r)
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([x - R * .9, y + R * .85, x + R * .9, y + R * 1.12], fill=(0, 0, 0, 110))
        sh = sh.filter(ImageFilter.GaussianBlur(R * .08))
        canvas.alpha_composite(sh)
    canvas.alpha_composite(b, (int(x - w / 2), int(y - h / 2)))
