#!/bin/bash
# 9:16 version of Welcome to France (uses fr_mix.wav + fr_info.json from build_fr.sh)
set -e
cd /home/user/new/cb
sed 's#<script src="fr_hq.js"></script>#<script src="fr_hq.js"></script><script src="bday_v.js"></script>#' fr.html > fr_v.html
END=$(python3 -c "import json;print(json.load(open('fr_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
TAG=fr9x16; K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  PAGE=fr_v.html node render.js frames 1080 1920 $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
  echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i fr_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 6M -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart Welcome_to_France_9x16.mp4
echo DONE9
