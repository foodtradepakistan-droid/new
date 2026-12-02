import os, itertools
from multiprocessing import Pool
import balls
from balls import ball, flag
from ph_script import C
balls.SS = 3
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
MOODS = ["normal", "angry", "smug", "happy", "sad", "closed"]
def job(a):
    code, mood, lk = a
    acc = C[code]["acc"]
    if acc == "shades" and mood != "normal": return
    ball(code, 260, look=LOOKS[lk], mood=mood, acc=acc).save(f"sprites/{code}_{mood}_{lk}.png")
if __name__ == "__main__":
    for c in ["esp", "brg"]: flag(c, 600, 400).save(f"flags/{c}.png")
    jobs = [j for j in itertools.product(["esp", "brg"], MOODS, LOOKS) ]
    with Pool(4) as p: p.map(job, jobs)
