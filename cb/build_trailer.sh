#!/bin/bash
set -e
cd /home/user/new/cb
PAGE=econ.html SID=trailer_data.js node render.js info 1920 1080 > trailer_info.json
INFO=trailer_info.json TLF=trailer_timeline.json OUTP=trailer_ DEFI=0.95 FLAT=1 python3 audio.py
ffmpeg -y -loglevel error -i trailer_voice.wav -i trailer_music.wav -i trailer_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.36[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.6[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-13:TP=-1.5:LRA=9" -ar 48000 -c:a pcm_s16le trailer_mix.wav
NF=$(python3 -c "import json;print(int(json.load(open('trailer_info.json'))['END']*30))"); HF=$((NF/2))
for RES in "1920 1080 16x9" "1080 1920 9x16"; do set -- $RES
  PAGE=econ.html SID=trailer_data.js node render.js frames $1 $2 0 $HF seg/tr_$3_a.mp4 >/dev/null &
  PAGE=econ.html SID=trailer_data.js node render.js frames $1 $2 $HF $NF seg/tr_$3_b.mp4 >/dev/null &
done; wait
for T in 16x9 9x16; do printf "file 'tr_${T}_a.mp4'\nfile 'tr_${T}_b.mp4'\n" > seg/tr_$T.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/tr_$T.txt -i trailer_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart Trailer_Richest_Countries_2026_$T.mp4; done
echo DONE trailer
