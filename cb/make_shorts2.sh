#!/bin/bash
set -e
cd /home/user/new/cb
for S in ${@:-envelope quiz battle}; do
  PAGE=shorts.html SID=$S node render.js info 1080 1920 > shorts_build/${S}_info.json
  INFO=shorts_build/${S}_info.json TLF=shorts_build/${S}_timeline.json OUTP=shorts_build/${S}_ DEFI=0.92 FLAT=1 python3 audio.py
  ffmpeg -y -loglevel error -i shorts_build/${S}_voice.wav -i shorts_build/${S}_music.wav -i shorts_build/${S}_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.34[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.6[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-13:TP=-1.5:LRA=9" -ar 48000 -c:a pcm_s16le shorts_build/${S}_mix.wav
  NF=$(python3 -c "import json;print(int(json.load(open('shorts_build/${S}_info.json'))['END']*30))")
  H=$((NF/2))
  PAGE=shorts.html SID=$S node render.js frames 1080 1920 0 $H shorts_build/${S}_a.mp4 > /dev/null &
  PAGE=shorts.html SID=$S node render.js frames 1080 1920 $H $NF shorts_build/${S}_b.mp4 > /dev/null &
  wait
  printf "file '${S}_a.mp4'\nfile '${S}_b.mp4'\n" > shorts_build/${S}.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i shorts_build/${S}.txt -i shorts_build/${S}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart shorts/Short_${S}.mp4
  echo "DONE $S"
done
