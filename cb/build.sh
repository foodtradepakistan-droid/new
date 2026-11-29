#!/bin/bash
set -e
cd /home/user/new/cb
END=$(python3 -c "import json;print(json.load(open('info.json'))['END'])")
NF=$(python3 -c "print(int($END*30))")
for RES in "1920 1080 16x9" "1080 1920 9x16"; do
  set -- $RES; W=$1; H=$2; TAG=$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do
    A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt
  done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "Top10_Military_Powers_2026_${TAG}.mp4"
  echo "DONE $TAG"
done
