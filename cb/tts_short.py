"""TTS for Shorts -> shorts_build/<id>_voice.wav + <id>_timeline.json"""
import json, sys, os, re, subprocess
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from script import C
import econ_script
C = {**C, **econ_script.C}
from short_scripts import SHORTS
SR = 24000
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
os.makedirs("shorts_build", exist_ok=True)
SAY = [("Salamat", "Sah-lah-maht"), ("po!", "poh!"), ("Türkiye", "Tur-kee-yay"), ("inshallah", "in-sha-allah"), ("U S A", "U S A"), ("K.O.", "K O")]
def spoken(t):
    for a, b in SAY: t = t.replace(a, b)
    return t
def gen(text, voice, speed):
    a, _ = k.create(spoken(text), voice=voice, speed=speed, lang="en-us")
    i = np.where(np.abs(a) > 0.008)[0]; return a[max(0, i[0] - 300):i[-1] + 1200].astype(np.float32)
def pitch(a, semi):
    if not semi: return a
    sf.write("shorts_build/_t.wav", a, SR); r = 2 ** (semi / 12)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "shorts_build/_t.wav", "-af", f"asetrate={int(SR*r)},aresample={SR},atempo={1/r:.5f}", "shorts_build/_p.wav"], check=True)
    return sf.read("shorts_build/_p.wav", dtype="float32")[0]
def sentences(t):
    return [p.strip() for p in re.findall(r"[^.!?]+[.!?]*", t) if p.strip() and p.strip() not in (".",)]
for sid in (sys.argv[1:] or SHORTS.keys()):
    t = 0.0; out = []; chunks = []
    for idx, ln in enumerate(SHORTS[sid]):
        spk = ln["spk"]
        voice, speed, semi = ("am_fenrir", 1.0, 0) if spk == "n" else (C[spk]["voice"], C[spk]["sp"], C[spk]["semi"])
        t += ln.get("pre", .2)
        pieces, words, pos = [], [], 0.0
        sents = sentences(ln["text"])
        for si, s in enumerate(sents):
            a = pitch(gen(s, voice, speed), semi); dur = len(a) / SR
            ws = s.split(); lens = np.array([len(w) + 1.5 for w in ws]); cum = np.concatenate([[0], np.cumsum(lens)]) / lens.sum() * (dur - .12)
            for w, c0, c1 in zip(ws, cum[:-1], cum[1:]):
                words.append(dict(w=w, t=round(t + pos + .04 + c0, 3), e=round(t + pos + .04 + c1, 3)))
            pieces.append(a); pos += dur
            if si < len(sents) - 1:
                g = .14 if ln["phase"] == "count" else .16
                if ln["phase"] == "count": g = .42
                pieces.append(np.zeros(int(g * SR), np.float32)); pos += g
        a = np.concatenate(pieces)
        hop = SR // 30; env = [float(np.sqrt(np.mean(a[i:i+hop] ** 2))) for i in range(0, len(a), hop)]; mx = max(env) or 1
        item = {kk: vv for kk, vv in ln.items() if kk != "pre"}
        item.update(i=idx, start=round(t, 3), end=round(t + len(a) / SR, 3), words=words, env=[round(e / mx, 3) for e in env])
        out.append(item); chunks.append((t, a)); t += len(a) / SR
    END = t + 3.2
    v = np.zeros(int(END * SR) + SR, np.float32)
    for st, a in chunks: i = int(st * SR); v[i:i + len(a)] += a
    sf.write(f"shorts_build/{sid}_voice.wav", v, SR)
    json.dump(dict(end=round(END, 3), lines=out), open(f"shorts_build/{sid}_timeline.json", "w"))
    print(sid, round(END, 1), "s")
