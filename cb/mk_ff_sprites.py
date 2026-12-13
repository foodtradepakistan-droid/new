import itertools, os
from multiprocessing import Pool
from PIL import Image
import balls
from balls import ball, flag
from ff_script import C, FLIPPABLE
balls.SS = 3
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
MOODS = ["normal", "angry", "smug", "happy", "sad", "closed"]
VAR = FLIPPABLE and [c + "_f" for c in FLIPPABLE] + ["irl_m"]
def acc(code): return C[code.split("_")[0]]["acc"]
def job(a):
    code, mood, lk = a
    if acc(code) == "shades" and mood != "normal": return
    fn = f"sprites/{code}_{mood}_{lk}.png"
    if os.path.exists(fn) and "_" not in code: return
    ball(code, 260, look=LOOKS[lk], mood=mood, acc=acc(code)).save(fn)
if __name__ == "__main__":
    for c, (w, h) in dict(pol=(800, 500), idn=(900, 600), mco=(750, 600), civ=(900, 600)).items():
        flag(c, w, h).save(f"flags/{c}.png")
    for v in VAR:
        b, m = v.split("_"); im = Image.open(f"flags/{b}.png")
        im.transpose(Image.FLIP_TOP_BOTTOM if m == "f" else Image.FLIP_LEFT_RIGHT).save(f"flags/{v}.png")
    jobs = list(itertools.product(list(C) + VAR, MOODS, LOOKS))
    with Pool(3) as p: p.map(job, jobs)
    print("done")
