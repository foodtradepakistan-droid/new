import itertools
from multiprocessing import Pool
import balls
from balls import ball, flag
balls.SS = 3
LOOKS = {"l": (-.6, 0), "c": (0, 0), "r": (.6, 0), "u": (0, -.45)}
MOODS = ["normal", "angry", "smug", "happy", "sad", "closed"]
CAST = {"chn": None, "ind": None, "jpn": "headband", "pak": "cap", "nga": None, "egy": "nemes", "zaf": None, "ken": None}
def job(a):
    code, mood, lk = a
    ball(code, 260, look=LOOKS[lk], mood=mood, acc=CAST[code]).save(f"sprites/{code}_{mood}_{lk}.png")
if __name__ == "__main__":
    for c in CAST:
        flag(c, 600, 400).save(f"flags/{c}.png")
    with Pool(4) as p: p.map(job, list(itertools.product(CAST, MOODS, LOOKS)))
