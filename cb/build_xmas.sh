#!/bin/bash
# The Longest Christmas (16:9 + 9:16). `./build_xmas.sh tts` regenerates voices first.
set -e
cd /home/user/new/cb
if [ "$1" == "tts" ]; then SCRIPT=xmas_script PFX=xmas_ python3 tts.py; rm -f xmas_timeline_raw.json xmas_voice_raw.wav; SCRIPT=xmas_script python3 sprites.py; fi
[ -f xmas_timeline_raw.json ] || python3 retime.py xmas_ '{"^(sept|oct|nov|simbang|party|noche|ny|jan|home)_": 1.0, "title_card": 0.8, "outro_end": 1.5}'
python3 mk_xmas.py
PAGE=xmas.html node render.js info 1920 1080 > xmas_info.json 2>/dev/null
PFX=xmas_ BELLS=1 MOOD='{"hook":"warm","title":"sting","sept":"happy","oct":"happy","nov":"comedy","simbang":"warm","party":"comedy","noche":"warm2","ny":"party","jan":"comedy","home":"happy","outro":"party"}' python3 bday_audio.py
ffmpeg -y -loglevel error -i xmas_voice.wav -i xmas_music.wav -i xmas_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.6[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le xmas_mix.wav
[ "$1" == "audio" ] && exit 0
sed 's#<script src="xmas_body.js"></script>#<script src="xmas_body.js"></script><script src="bday_v.js"></script>#' xmas.html > xmas_v.html
END=$(python3 -c "import json;print(json.load(open('xmas_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
for RES in "1920 1080 16x9 xmas.html" "1080 1920 9x16 xmas_v.html"; do set -- $RES; TAG=xm$3; K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt; mkdir -p seg
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=$4 node render.js frames $1 $2 $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i xmas_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 6M -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart The_Longest_Christmas_$3.mp4
  echo "DONE $3"; done
echo ALLDONE
