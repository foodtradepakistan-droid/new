import json, bday_script as s
tl = json.load(open('bday_timeline.json'))
open('bday_data.js', 'w').write('window.DATA=' + json.dumps(dict(tl=tl, C=s.C, STATS={}, ORDER=[], SHOTS={}, GEO={}, ENT={}, JOIN={}, CAP={}), separators=(',', ':')) + ';')
html = '''<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
@font-face{font-family:'B';src:url('file:///usr/share/fonts/opentype/inter/InterDisplay-Black.otf')}
@font-face{font-family:'X';src:url('file:///usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf')}
html,body{margin:0;background:#000}canvas{display:block}
</style>
<script>window.THEME='party';window.SKIP_CORE_EVENTS=true;</script>
<script src="bday_data.js"></script>
</head><body><canvas id="c"></canvas>
<script src="lib.js"></script>
<script src="bday_body.js"></script>
</body></html>'''
open('bday.html', 'w').write(html)
