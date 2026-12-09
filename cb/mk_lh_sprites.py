import itertools, os
from multiprocessing import Pool
import balls
from balls import ball, flag
from lh_script import C
balls.SS = 3
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
MOODS = ["normal", "angry", "smug", "happy", "sad", "closed"]
os.makedirs("sprites", exist_ok=True)
def job(a):
    code, mood, lk = a
    acc = C[code]["acc"]
    if acc == "shades" and mood != "normal":
        return
    ball(code, 260, look=LOOKS[lk], mood=mood, acc=acc).save(f"sprites/{code}_{mood}_{lk}.png")
if __name__ == "__main__":
    for c in ["can", "kwt", "vnm", "hkg", "isr"]:
        flag(c, 600, 300 if c in ("can", "kwt") else 400 if c != "isr" else 436).save(f"flags/{c}.png")
    with Pool(2) as p: p.map(job, list(itertools.product(C, MOODS, LOOKS)))
    print(len(os.listdir("sprites")))
