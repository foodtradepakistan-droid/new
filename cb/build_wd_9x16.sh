#!/bin/bash
# 9:16 version: reuses wd_mix.wav from build_wd.sh (same timeline)
set -e
cd /home/user/new/cb
END=$(python3 -c "import json;print(json.load(open('wd_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
W=1080; H=1920; TAG=w9x16
K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  PAGE=wd.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
  echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i wd_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 8M -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "What_If_USA_Died_Every_Country_Reacts_9x16.mp4"
echo ALLDONE
