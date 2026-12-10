#!/bin/bash
# Where the Heart Beats Home (user MP3): lyrics aligned word-by-word -> Philippines karaoke video (16x9 + 9x16)
set -e
cd /home/user/new/cb
python3 lyric_align.py ph_song_lyrics.txt Where_the_Heart_Beats_Home.mp3 ph_song_beats.json ph_song ph_song_words_medium.json ph_song_words_small.json > /dev/null
python3 - <<'PY'
import json
tl=json.load(open('ph_song_timeline.json'));g=json.load(open('geo/phl.json'))
keep={k:[[[round(x,3),round(y,3)] for x,y in p] for p in v] for k,v in g.items() if k in('PHL:L','PHL:V','PHL:M','MYS','IDN','TWN','VNM','CHN','BRN')}
open('ph_song_data.js','w').write('window.SONG2='+json.dumps(tl,ensure_ascii=False)+';\nwindow.GEO={};\nwindow.PHGEO='+json.dumps(keep,separators=(',',':'))+';\n')
PY
sed 's#<script src="song2_data.js"></script>#<script src="ph_song_data.js"></script>#' song2_head.part > ph_song.html && python3 -c "b=open('ph_song_body.part').read();t=open('ph_thumbs.part').read();i=b.rindex('</script>');open('ph_song.html','a').write(b[:i]+t+b[i:])"
[ "$1" = "html" ] && exit 0
END=$(python3 -c "import json;print(json.load(open('ph_song_timeline.json'))['end'])"); NF=$(python3 -c "print(int($END*30))")
mkdir -p seg
IFS=',' read -ra FS <<< "${FORMATS:-1920 1080 16x9,1080 1920 9x16}"
for RES in "${FS[@]}"; do set -- $RES; W=$1; H=$2; TAG=phs$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=ph_song.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i Where_the_Heart_Beats_Home.mp3 -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 8M -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart "Where_the_Heart_Beats_Home_$3.mp4"
  echo "DONE $3"
done
