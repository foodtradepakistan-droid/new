"""Generate all voice lines with Kokoro, build voice.wav + timeline.json (with word timings)."""
import json, re, subprocess, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import os, importlib
_m = importlib.import_module(os.environ.get('SCRIPT', 'script')); L, C = _m.L, _m.C
PFX = os.environ.get('PFX', '')

SR = 24000
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
os.makedirs("lines", exist_ok=True)

SAY = [("Ordem e Progresso", "Or-dem ee Pro-gress-oh"), ("Rio de Janeiro", "Ree-oh deh Zha-nay-roh"), ("Non.", "Nohn."), ("Mosaddegh", "Mo-sah-degh"), ("Khamenei", "Kha-meh-nay-ee"), ("Qasem", "Ghah-sem"), ("Ruhollah", "Roo-hol-lah"), ("Hormuz", "Hor-mooz"), ("Isfahan", "Is-fa-hahn"), ("SAVAK", "Sah-vahk"), ("Topkapı", "Top-kah-puh"), ("Salve!", "Sal-weh!"), ("Cato", "Kay-toe"), ("lauzinaj", "low-zee-nahj"), ("Gaziantep", "Gah-zee-ahn-tep"), ("Lapulapu", "Lah-poo-lah-poo"), ("Legazpi", "Leh-gahs-pee"), ("baybayin", "bye-bye-yin"), ("barangays", "bah-rahng-guys"), ("datus", "dah-toos"), ("Maguindanao", "Mah-ghin-dah-now"), ("Katipunan", "Kah-tee-poo-nahn"), ("Bonifacio", "Boh-nee-fah-see-oh"), ("Aguinaldo", "Ah-ghee-nahl-doh"), ("Kawit", "Kah-weet"), ("Cavite", "Kah-vee-teh"), ("Leyte", "Lay-tay"), ("Mabuhay", "Mah-boo-high"), ("Ninoy", "Nee-noy"), ("Visayas", "Vee-sah-yahs"), ("Mindanao", "Min-dah-now"), ("Filipinas", "Fee-lee-pee-nahs"), ("Mayon", "Mah-yon"), ("Rizal", "Ree-sahl"), ("Andrés", "Ahn-dress"), ("Bataan", "Bah-tah-ahn"), ("Islas", "Eez-lahs"), ("Mactan", "Mahk-tahn"), ("Corazon", "Koh-rah-sohn"), ("Tondo", "Tohn-doh"), ("Pedro Flores", "Pedro Flor-ess"), ("EDSA", "Ed-sah"), ("Bohol", "Bo-hohl"), ("López", "Lo-pez"), ("Spanische Windtorte", "Shpahnisheh Vindtorteh"), ("Sachse", "Saxeh"), ("schaum torte", "shaum torte"), ("Servus", "Zervoos"), ("Duyfken", "Dife-ken"), ("Canberra", "Can-bra"), ("Anzac", "An-zak"), ("Zindabad", "Zinda-baad"), ("Bunyan-um-Marsoos", "Boon-yaan-um-Mar-soos"), ("Sindoor", "Sin-door"), ("Pahalgam", "Pahal-gaam"), ("Abhinandan", "Abhi-nun-dun"), ("Kargil", "Kar-gil"), ("Siachen", "See-a-chen"), ("Chagai", "Cha-gai"), ("Simla", "Shimla"), ("Wagah-Attari", "Waa-gah Atta-ree"), ("Kartarpur", "Kar-tar-pur"), ("Balakot", "Baala-kot"), ("Pulwama", "Pul-waa-ma"), ("MiG-21", "Mig twenty-one"), ("F-16", "F sixteen"), ("Ypres", "Eepruh"), ("Vite!", "Veet!"), ("Oui.", "Wee."), ("Gavrilo Princip", "Gavreelo Printsip"), ("Sarajevo", "Sarayevo"), ("Alsace-Lorraine", "Alsass Lorraine"), ("Tsar", "Zar"), ("Somme", "Som"), ("Brest-Litovsk", "Brest Litovsk"), ("U-boats", "U boats"), ("I M F", "I M F"), ("G'day", "G day"), ("Salamat", "Sah-lah-maht"), ("po!", "poh!"), ("Liechtenstein", "Lick-ten-stine"), ("Türkiye", "Tur-kee-yay"), ("F-35B", "F thirty-five B"), ("F-35", "F thirty-five"), ("JF-17", "J F seventeen"),
       ("K2", "K two"), ("K9", "K nine"), ("K-pop", "K pop"), ("Cavour", "Kavoor"), ("E.U.", "E U"), ("U.S.", "U S"),
       ("Demafelis", "Deh-mah-feh-lees"), ("Jullebee", "Joo-leh-bee"), ("Ranara", "Rah-nah-rah"), ("Quezon", "Keh-sohn"), ("Saranghae", "Sah-rahng-heh"), ("hyung", "hyoong"), ("Duterte", "Doo-ter-teh"), ("Spratlys", "Sprat-lees"), ("Kuya", "Koo-yah"), ("AUKUS", "Aw-kus"), ("H-1B", "H one B"), ("NBA", "N B A"), ("Nyet", "Nyet"), ("inshallah", "in-sha-allah"), ("Amerika", "America"), ("Hon hon", "Hohn hohn")]


def spoken(t):
    for a, b in SAY:
        t = t.replace(a, b)
    return t


def gen(text, voice, speed):
    a, sr = k.create(spoken(text), voice=voice, speed=speed, lang="en-us")
    i = np.where(np.abs(a) > 0.008)[0]
    return a[max(0, i[0] - 300):i[-1] + 1200].astype(np.float32)


def pitch(a, semi):
    if not semi:
        return a
    sf.write("lines/_t.wav", a, SR)
    r = 2 ** (semi / 12)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "lines/_t.wav", "-af",
                    f"asetrate={int(SR * r)},aresample={SR},atempo={1 / r:.5f}", "lines/_p.wav"], check=True)
    b, _ = sf.read("lines/_p.wav", dtype="float32")
    return b


def sentences(t):
    parts = re.findall(r"[^.!?]+[.!?]*(?:\.\.\.)?", t)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if out and (len(p) < 3 or p in ("..", ".")):
            out[-1] += p
        else:
            out.append(p)
    return out


timeline, chunks, t = [], [], float(os.environ.get("T0", "0.6"))
prev_block = None
for idx, ln in enumerate(L):
    spk = ln["spk"]
    if spk == "n":
        voice, speed, semi = "am_fenrir", float(os.environ.get("NSP", "0.95")), 0
    else:
        c = C[spk]; voice, speed, semi = c["voice"], c["sp"], c["semi"]
    if "sp" in ln:
        speed = ln["sp"]
    # pre-gap
    if "pre" in ln:
        t += ln["pre"]
    elif ln["phase"] == "reveal":
        t += 1.5      # rank-number slam transition
    elif ln["block"] != prev_block and prev_block is not None:
        t += 0.7
    elif ln["phase"] == "fact":
        t += 0.35
    elif ln["block"] == "explain" and ln["phase"] == "gauge":
        t += 0.4
    else:
        t += 0.18
    if ln["block"] in ("explain", "promo") and prev_block == "hook":
        t += 2.6      # title slam
    prev_block = ln["block"]
    # generate sentence by sentence for exact sentence timing
    sents = sentences(ln["text"])
    pieces, words, pos = [], [], 0.0
    for si, s in enumerate(sents):
        a = pitch(gen(s, voice, speed), semi)
        dur = len(a) / SR
        ws = s.split()
        lens = np.array([len(w) + 1.5 for w in ws], float)
        # leave small lead-in/out silence
        lead, tail = 0.04, 0.08
        cum = np.concatenate([[0], np.cumsum(lens)]) / lens.sum() * (dur - lead - tail)
        for w, c0, c1 in zip(ws, cum[:-1], cum[1:]):
            words.append(dict(w=w, t=round(t + pos + lead + c0, 3), e=round(t + pos + lead + c1, 3)))
        pieces.append(a)
        pos += dur
        if si < len(sents) - 1:
            gap = 0.32 if s.endswith("...") else 0.2
            pieces.append(np.zeros(int(gap * SR), np.float32)); pos += gap
    a = np.concatenate(pieces)
    # envelope for talking animation (30 fps)
    hop = SR // 30
    env = [round(float(np.sqrt(np.mean(a[i:i + hop] ** 2))), 4) for i in range(0, len(a), hop)]
    mx = max(env) or 1
    env = [round(e / mx, 3) for e in env]
    item = dict(ln, i=idx, start=round(t, 3), end=round(t + len(a) / SR, 3), words=words, env=env)
    timeline.append(item)
    chunks.append((t, a))
    t += len(a) / SR
    print(f"{idx:3d} {ln['block']:8s} {spk:4s} {t:7.2f}  {ln['text'][:60]}")

END = t + 4.0
voice = np.zeros(int(END * SR) + SR, np.float32)
for st, a in chunks:
    i = int(st * SR); voice[i:i + len(a)] += a
sf.write(PFX + "voice.wav", voice, SR)
json.dump(dict(end=round(END, 3), lines=timeline), open(PFX + "timeline.json", "w"))
print("TOTAL", round(END, 1), "s")
