#!/bin/bash
set -e
cd /home/user/new/cb
PAGE=lh.html node render.js info 1920 1080 > lh_info.json 2>/dev/null
INFO=lh_info.json TLF=lh_timeline.json OUTP=lh_ INTJSON='{"c0":1.0,"c10":0.85,"c9":0.55,"c8":0.6,"c7":0.7,"c6":0.65,"c5":0.7,"c4":0.6,"c3":0.85,"c2":0.8,"c1":1.0,"c99":0.9}' python3 audio.py
ffmpeg -y -loglevel error -i lh_voice.wav -i lh_music.wav -i lh_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.3[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.55[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le lh_mix.wav
END=$(python3 -c "import json;print(json.load(open('lh_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
W=1920; H=1080; TAG=l16x9
K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  PAGE=lh.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
  echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i lh_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 6.2M -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "Countries_Love_or_Hate_Philippines_16x9.mp4"
echo ALLDONE
