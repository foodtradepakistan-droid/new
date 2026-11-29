"""3 A/B-test thumbnails (1280x720) + vertical covers (1080x1920)."""
import random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

FB = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
F = lambda s: ImageFont.truetype(FB, int(s))


def grad(W, H, top, bot):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H; d.line([0, y, W, y], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    return im


def glow(im, box, col, blur, a=200):
    g = Image.new('L', im.size, 0); ImageDraw.Draw(g).ellipse(box, fill=a); g = g.filter(ImageFilter.GaussianBlur(blur))
    im.paste(col, (0, 0), g)


def rays(im, cx, cy, col, n=18, a=55):
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m); R = max(im.size) * 1.5
    for i in range(n):
        t0 = i * 2 * math.pi / n; t1 = t0 + math.pi / n * .6
        d.polygon([(cx, cy), (cx + R * math.cos(t0), cy + R * math.sin(t0)), (cx + R * math.cos(t1), cy + R * math.sin(t1))], fill=a)
    im.paste(col, (0, 0), m.filter(ImageFilter.GaussianBlur(3)))


def skyline(im, h=90, seed=3, col=(8, 8, 12)):
    W, H = im.size; random.seed(seed); d = ImageDraw.Draw(im); x = 0
    while x < W:
        w = random.randint(18, 55); bh = random.randint(25, 100); d.rectangle([x, H - h - bh, x + w, H], fill=col); x += w + 2
    d.rectangle([0, H - h, W, H], fill=col)


def put(im, name, cx, cy, s, shadow=True, outline=None):
    b = Image.open(f'sprites/{name}.png').convert('RGBA'); sz = int(936 * s); b = b.resize((sz, sz), Image.LANCZOS)
    if outline:  # glow outline to pop off background
        a = b.split()[3].filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(8))
        o = Image.new('RGBA', b.size, outline); o.putalpha(a); im.paste(o, (int(cx - sz / 2), int(cy - sz / 2)), o)
    if shadow:
        sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).ellipse([cx - sz * .26, cy + sz * .25, cx + sz * .26, cy + sz * .31], fill=150)
        im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(12)))
    im.paste(b, (int(cx - sz / 2), int(cy - sz / 2)), b)


def T(im, s, xy, size, fill, sw=None, anchor='mm', rot=0):
    sw = sw if sw is not None else max(4, int(size * .11))
    if rot:
        f = F(size); l, t, r, b = ImageDraw.Draw(im).textbbox((0, 0), s, font=f, stroke_width=sw)
        layer = Image.new('RGBA', (r - l + 40, b - t + 40), (0, 0, 0, 0))
        ImageDraw.Draw(layer).text((20 - l, 20 - t), s, font=f, fill=fill, stroke_width=sw, stroke_fill='black')
        layer = layer.rotate(rot, expand=True, resample=Image.BICUBIC)
        im.paste(layer, (int(xy[0] - layer.width / 2), int(xy[1] - layer.height / 2)), layer); return
    ImageDraw.Draw(im).text(xy, s, font=F(size), fill=fill, anchor=anchor, stroke_width=sw, stroke_fill='black')


def arrow(im, x0, y0, x1, y1, col, w=22):
    d = ImageDraw.Draw(im); ang = math.atan2(y1 - y0, x1 - x0)
    d.line([x0, y0, x1, y1], fill='black', width=w + 12); d.line([x0, y0, x1, y1], fill=col, width=w)
    hx, hy = x1 + math.cos(ang) * 30, y1 + math.sin(ang) * 30
    pts = [(hx, hy), (x1 + math.cos(ang + 2.4) * 55, y1 + math.sin(ang + 2.4) * 55), (x1 + math.cos(ang - 2.4) * 55, y1 + math.sin(ang - 2.4) * 55)]
    d.polygon(pts, fill=col, outline='black', width=6)


# ---------------- A: "Who's #1?" trio (existing concept, punchier) ----------------
def thumb_A(W=1280, H=720):
    im = grad(W, H, (22, 10, 34), (170, 60, 20))
    glow(im, [W * .15, H * .35, W * .85, H * 1.25], (255, 170, 80), 110)
    rays(im, W / 2, H * .62, (255, 225, 160), 16, 40)
    skyline(im, 70)
    put(im, 'rus_angry_r', 245, 480, .6, outline=(255, 255, 255, 130))
    put(im, 'chn_angry_l', 1035, 480, .6, outline=(255, 255, 255, 130))
    put(im, 'usa_normal_c', 640, 450, .8, outline=(255, 210, 80, 220))
    T(im, 'STRONGEST', (W / 2, 78), 118, '#FFC83D', 14)
    T(im, 'MILITARY 2026', (W / 2, 182), 84, 'white', 11)
    d = ImageDraw.Draw(im); d.rounded_rectangle([W / 2 - 115, 600, W / 2 + 115, 700], radius=50, fill='#E8392B', outline='black', width=7)
    T(im, '#1?', (W / 2, 650), 80, 'white', 8)
    return im


# ---------------- B: USA vs RUSSIA "0.005" gap ----------------
def thumb_B(W=1280, H=720):
    L = grad(W, H, (10, 20, 70), (40, 70, 170)); R = grad(W, H, (90, 10, 10), (190, 40, 30))
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(W * .56, 0), (W, 0), (W, H), (W * .44, H)], fill=255)
    im = Image.composite(R, L, m)
    d = ImageDraw.Draw(im); d.line([(W * .56, 0), (W * .44, H)], fill='white', width=14); d.line([(W * .56, 0), (W * .44, H)], fill='black', width=5)
    glow(im, [W * .05, H * .2, W * .5, H * 1.1], (120, 170, 255), 90, 140); glow(im, [W * .5, H * .2, W * .95, H * 1.1], (255, 120, 90), 90, 140)
    put(im, 'usa_normal_r', 300, 455, .66, outline=(255, 255, 255, 160))
    put(im, 'rus_angry_l', 980, 455, .66, outline=(255, 255, 255, 160))
    T(im, '#1', (300, 80), 110, '#FFC83D', 12); T(im, '#2', (980, 80), 110, 'white', 12)
    # gap badge
    d = ImageDraw.Draw(im); d.rounded_rectangle([W / 2 - 230, 560, W / 2 + 230, 690], radius=30, fill='#FFC83D', outline='black', width=8)
    T(im, 'GAP: 0.005', (W / 2, 625), 74, '#111', 0)
    T(im, 'SO CLOSE?!', (W / 2, 205), 64, 'white', 10, rot=6)
    return im


# ---------------- C: mystery crown lineup ----------------
def thumb_C(W=1280, H=720):
    im = grad(W, H, (8, 12, 26), (16, 30, 60))
    rays(im, W / 2, H * .45, (255, 200, 60), 22, 45)
    glow(im, [W * .3, H * .05, W * .7, H * .85], (255, 190, 60), 90, 170)
    # mystery ball with crown
    cx, cy, r = W / 2, 388, 148
    a = Image.new('L', im.size, 0); ImageDraw.Draw(a).ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=255)
    im.paste((255, 200, 60), (0, 0), a.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill='#0b0b0f', outline='black', width=10)
    T(im, '?', (cx, cy + 8), 220, '#FFC83D', 12)
    # crown
    cw, ch, cy0 = 190, 95, cy - r - 30
    pts = [(cx - cw / 2, cy0 + ch / 2), (cx - cw / 2, cy0 - ch / 2), (cx - cw / 4, cy0), (cx, cy0 - ch * .7), (cx + cw / 4, cy0), (cx + cw / 2, cy0 - ch / 2), (cx + cw / 2, cy0 + ch / 2)]
    d.polygon(pts, fill='#FFC83D', outline='black', width=8)
    for px in (cx - cw / 2, cx, cx + cw / 2):
        py = cy0 - ch / 2 if px != cx else cy0 - ch * .7
        d.ellipse([px - 14, py - 14, px + 14, py + 14], fill='#E8392B', outline='black', width=5)
    # row of contenders
    row = ['ind_angry_u', 'gbr_normal_u', 'chn_smug_u', 'rus_smug_u', 'usa_normal_u', 'fra_smug_u', 'jpn_normal_u', 'kor_normal_u', 'pak_angry_u']
    order = [4, 3, 2, 5, 1, 6, 0, 7, 8]
    pos = [(W * (.07 + i * .108), 622 + abs(i - 4) * 4) for i in range(9)]
    for i, k in enumerate(order):
        x, y = pos[i]; put(im, row[k], x, y, .29, shadow=False)
    T(im, "WHO'S #1?", (W * .5, 62), 96, 'white', 12)
    T(im, '2026', (W * .85, 360), 92, '#FFC83D', 11, rot=-10)
    T(im, 'TOP 10', (W * .15, 360), 92, '#E8392B', 11, rot=10)
    return im


# ---------------- vertical cover (Shorts / TikTok / Reels) ----------------
def cover_V(W=1080, H=1920):
    im = grad(W, H, (22, 10, 34), (170, 60, 20))
    glow(im, [-200, H * .35, W + 200, H * 1.2], (255, 170, 80), 140)
    rays(im, W / 2, H * .55, (255, 225, 160), 16, 40); skyline(im, 140, 5)
    T(im, 'TOP 10', (W / 2, 230), 220, '#FFC83D', 22)
    T(im, 'STRONGEST', (W / 2, 420), 130, 'white', 15); T(im, 'MILITARIES', (W / 2, 560), 130, 'white', 15)
    d = ImageDraw.Draw(im); d.rounded_rectangle([W / 2 - 170, 650, W / 2 + 170, 760], radius=55, fill='#E8392B', outline='black', width=8); T(im, '2026', (W / 2, 705), 86, 'white', 8)
    put(im, 'rus_angry_r', 250, 1260, .55, outline=(255, 255, 255, 130)); put(im, 'chn_angry_l', 830, 1260, .55, outline=(255, 255, 255, 130))
    put(im, 'usa_normal_c', 540, 1150, .72, outline=(255, 210, 80, 220))
    T(im, '#1?', (W / 2, 1600), 170, '#FFC83D', 18)
    return im


if __name__ == '__main__':
    thumb_A().save('Thumbnail_A_Whos1_Trio.jpg', quality=93)
    thumb_B().save('Thumbnail_B_USA_vs_Russia_Gap.jpg', quality=93)
    thumb_C().save('Thumbnail_C_Mystery_Crown.jpg', quality=93)
    cover_V().save('Cover_9x16.jpg', quality=93)
    # side-by-side preview (as seen small in YouTube feed)
    ims = [Image.open(f) for f in ['Thumbnail_A_Whos1_Trio.jpg', 'Thumbnail_B_USA_vs_Russia_Gap.jpg', 'Thumbnail_C_Mystery_Crown.jpg']]
    S = Image.new('RGB', (1280 * 3 + 40, 720), 'white')
    for i, x in enumerate(ims): S.paste(x, (i * 1300, 0))
    S.resize((S.width // 2, 360)).save('sheet_thumbs.jpg', quality=90)
    print('ok')
