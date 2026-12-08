#!/bin/bash
# Roll Around Europe: lyrics aligned to the user's MP3 -> karaoke countryball video (16x9 + 9x16)
# needs: Roll_Around_Europe.mp3, song2_words.json (+ song2_words_small.json) from faster-whisper, song2_beats.json (librosa)
set -e
cd /home/user/new/cb
python3 song2_align.py > /dev/null
python3 -c "
import json;tl=json.load(open('song2_timeline.json'));geo=open('song_data.js').read().split('window.GEO=')[1]
open('song2_data.js','w').write('window.SONG2='+json.dumps(tl)+';\nwindow.GEO='+geo)"
cat song2_head.part song2_body.part > song2.html
END=$(python3 -c "import json;print(json.load(open('song2_timeline.json'))['end'])"); NF=$(python3 -c "print(int($END*30))")
mkdir -p seg
for RES in "${FORMATS:-1920 1080 16x9,1080 1920 9x16}"; do :; done
IFS=',' read -ra FS <<< "${FORMATS:-1920 1080 16x9,1080 1920 9x16}"
for RES in "${FS[@]}"; do set -- $RES; W=$1; H=$2; TAG=rae$3
  K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
  for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
    PAGE=song2.html node render.js frames $W $H $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
    echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
  wait
  ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i Roll_Around_Europe.mp3 -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 8M -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 320k -shortest -movflags +faststart "Roll_Around_Europe_$3.mp4"
  echo "DONE $3"
done
