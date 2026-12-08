"""Bundle song timeline + Europe outlines for song.html"""
import json
tl = json.load(open("song_timeline.json"))
geo = json.load(open("geo/europe.json"))
geo = {k: [[[round(x, 2), round(y, 2)] for x, y in poly] for poly in v] for k, v in geo.items()}
open("song_data.js", "w").write("window.SONG=" + json.dumps(tl) + ";\nwindow.GEO=" + json.dumps(geo, separators=(",", ":")) + ";\n")
print("ok", len(tl["lines"]))
