#!/bin/bash
# Europe Capitals Song: vocals -> music/mix -> video (16x9 + 9x16)
set -e
cd /home/user/new/cb
[ -f song_lead.wav ] || python3 sing.py
python3 song_music.py
ffmpeg -y -loglevel error -i song_mix_raw.wav -af "acompressor=threshold=0.25:ratio=2.5:attack=10:release=120,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.2:LRA=9" -ar 48000 song_mix.wav
python3 mk_song_data.py
END=$(python3 -c "import json;print(json.load(open('song_timeline.json'))['end'])"); NF=$(python3 -c "print(int($END*30))")
mkdir -p seg
for RES in "1920 1080 16x9" "1080 1920 9x16"; do set -- $RES; W=$1; H=$2; TAG=song$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=song.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i song_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 8M -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "Europe_Capitals_Song_$3.mp4"
  echo "DONE $3"
done
