#!/bin/bash
set -e
cd /home/user/new/cb
PAGE=court2.html node render.js info 1920 1080 > court2_info.json 2>/dev/null
INFO=court2_info.json TLF=court2_timeline.json OUTP=court2_ INTJSON='{"c0":1.0,"c1":0.45,"c2":0.7,"c3":0.6,"c4":0.75,"c5":0.65,"c6":0.95,"c7":0.6,"c9":0.85}' python3 audio.py
ffmpeg -y -loglevel error -i court2_voice.wav -i court2_music.wav -i court2_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.3[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.55[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le court2_mix.wav
END=$(python3 -c "import json;print(json.load(open('court2_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
for RES in "1920 1080 16x9" "1080 1920 9x16"; do set -- $RES; W=$1; H=$2; TAG=cu$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=court2.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i court2_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 9M -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "Countryball_Court_Ep2_Baklava_$3.mp4"
  echo "DONE $3"
done
echo ALLDONE
