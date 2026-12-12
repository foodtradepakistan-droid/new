import os, itertools
from multiprocessing import Pool
import balls
from balls import ball
import importlib, os as _os; C = importlib.import_module(_os.environ.get("SCRIPT", "script")).C
balls.SS = 3
R = 260
os.makedirs("sprites", exist_ok=True)
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
MOODS = ["normal", "angry", "smug", "happy", "sad", "closed"]
def job(a):
    code, mood, lk = a
    acc = C[code]["acc"]
    if acc == "shades" and mood not in ("normal",):
        return
    ball(code, R, look=LOOKS[lk], mood=mood, acc=acc).save(f"sprites/{code}_{mood}_{lk}.png", optimize=False)
if __name__ == "__main__":
    jobs = list(itertools.product(C.keys(), MOODS, LOOKS.keys()))
    with Pool(3) as p: p.map(job, jobs)
    print(len(os.listdir("sprites")))
