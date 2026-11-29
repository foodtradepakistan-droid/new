"""Cut 5 YouTube Shorts from the 9:16 render, each ending with a narrated CTA end card."""
import json, os, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from kokoro_onnx import Kokoro

SRC = "Top10_Military_Powers_2026_9x16.mp4"
tl = json.load(open("timeline.json"))
L = tl["lines"]
os.makedirs("shorts", exist_ok=True)
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
F = lambda s: ImageFont.truetype(FB, int(s))


def blk(b):
    ls = [l for l in L if l["block"] == b]
    s = ls[0]["start"] - (1.5 if ls[0]["phase"] == "reveal" else 0.5)
    return s, ls[-1]["end"] + 0.6


def line_end(block, phase):
    return [l for l in L if l["block"] == block and l["phase"] == phase][-1]["end"] + 0.5


SHORTS = [
    dict(id="1_gap", start=0.45, end=line_end("hook", "gap"), top="WHO'S #1?",
         cta="So who is number one? Watch the full top ten. Link below."),
    dict(id="2_uk", start=blk("gbr")[0] + .3, end=blk("gbr")[1], top="SEE WHO BEAT BRITAIN",
         cta="See who beat Britain in the full top ten. Link below."),
    dict(id="3_india", start=blk("top4")[0], end=blk("ind")[1], top="WHO MADE THE TOP 3?",
         cta="Who made the top three? Watch the full video. Link below."),
    dict(id="4_russia", start=blk("rus")[0] + .3, end=blk("rus")[1], top="AND #1 IS...",
         cta="And number one? Watch the full ranking. Link below."),
    dict(id="5_pakistan", start=blk("pak")[0] + .3, end=blk("pak")[1], top="FULL TOP 10",
         cta="Now see the full top ten strongest militaries. Link below."),
]

k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")


def endcard(frame_png, out_png, top):
    W, H = 1080, 1920
    bg = Image.open(frame_png).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(22))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), .55)
    d = ImageDraw.Draw(bg)

    def T(s, y, size, fill, sw=None):
        d.text((W / 2, y), s, font=F(size), fill=fill, anchor="mm", stroke_width=sw if sw is not None else int(size * .11), stroke_fill="black")
    sz = 110
    while d.textlength(top, font=F(sz)) > W * .86: sz -= 4
    T(top, 360, sz, "#FFC83D")
    T("WATCH THE", 520, 92, "white"); T("FULL VIDEO", 625, 110, "white")
    th = Image.open("Thumbnail_A_Whos1_Trio.jpg").resize((900, 506), Image.LANCZOS)
    x0, y0 = (W - 900) // 2, 740
    d.rounded_rectangle([x0 - 10, y0 - 10, x0 + 910, y0 + 516], radius=26, fill="#FFC83D")
    bg.paste(th, (x0, y0))
    cx, cy = W / 2, y0 + 253
    d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], fill=(230, 33, 23), outline="black", width=6)
    d.polygon([(cx - 26, cy - 42), (cx - 26, cy + 42), (cx + 46, cy)], fill="white")
    T("TAP THE LINK BELOW", 1385, 66, "white")
    # arrow pointing down-left to the Shorts related-video link
    d.line([(560, 1450), (300, 1660)], fill="black", width=40); d.line([(560, 1450), (300, 1660)], fill="#FFC83D", width=24)
    d.polygon([(250, 1700), (270, 1590), (360, 1680)], fill="#FFC83D", outline="black", width=6)
    bg.save(out_png)


for s in SHORTS:
    sid = s["id"]; base = f"shorts/{sid}"
    dur = s["end"] - s["start"]
    # 1) clip
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{s['start']:.3f}", "-i", SRC, "-t", f"{dur:.3f}",
                    "-af", f"afade=t=out:st={dur - .35:.3f}:d=0.35", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", f"{base}_clip.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.1", "-i", f"{base}_clip.mp4", "-frames:v", "1", f"{base}_last.png"], check=True)
    endcard(f"{base}_last.png", f"{base}_card.png", s["top"])
    # 2) CTA voice
    a, sr = k.create(s["cta"], voice="am_fenrir", speed=0.95, lang="en-us")
    i = np.where(np.abs(a) > .008)[0]; a = a[max(0, i[0] - 300):i[-1] + 1200]
    sf.write(f"{base}_cta.wav", a, sr)
    cd = len(a) / sr + 1.2
    # 3) end card video (subtle zoom) + CTA voice over music bed
    mstart = s["end"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", f"{base}_card.png",
                    "-ss", f"{mstart:.3f}", "-i", "music.wav", "-i", f"{base}_cta.wav",
                    "-filter_complex",
                    f"[0]scale=1188:2112,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p[v];"
                    f"[1]volume=0.22,afade=t=in:d=0.3,afade=t=out:st={cd - .5:.3f}:d=0.5[m];[2]adelay=250|250,volume=1.6[c];"
                    f"[m][c]amix=inputs=2:normalize=0,aresample=48000,aformat=channel_layouts=stereo[a]",
                    "-map", "[v]", "-map", "[a]", "-t", f"{cd:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k", f"{base}_end.mp4"], check=True)
    # 4) concat
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{base}_clip.mp4", "-i", f"{base}_end.mp4", "-filter_complex",
                    "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5[an]", "-map", "[v]", "-map", "[an]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-movflags", "+faststart", f"shorts/Short_{sid}.mp4"], check=True)
    for ext in ("_clip.mp4", "_end.mp4", "_last.png", "_cta.wav"):
        os.remove(base + ext)
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"shorts/Short_{sid}.mp4"], capture_output=True, text=True).stdout.strip()
    print(sid, round(float(out), 1), "s")
