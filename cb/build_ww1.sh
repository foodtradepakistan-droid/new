#!/bin/bash
set -e
cd /home/user/new/cb
PAGE=ww1.html node render.js info 1920 1080 > ww1_info.json 2>/dev/null
INFO=ww1_info.json TLF=ww1_timeline.json OUTP=ww1_ INTJSON='{"c0":0.9,"c1":0.55,"c2":0.75,"c3":0.85,"c4":0.4,"c5":0.75,"c6":0.95,"c7":0.7,"c8":0.9,"c9":0.35}' python3 audio.py
ffmpeg -y -loglevel error -i ww1_voice.wav -i ww1_music.wav -i ww1_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.28[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.55[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le ww1_mix.wav
END=$(python3 -c "import json;print(json.load(open('ww1_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
for RES in "1920 1080 16x9" "1080 1920 9x16"; do set -- $RES; W=$1; H=$2; TAG=w$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=ww1.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i ww1_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "Countryballs_World_War_1_$3.mp4"
  echo "DONE $3"
done
