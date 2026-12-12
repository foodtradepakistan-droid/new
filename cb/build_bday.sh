#!/bin/bash
# Philippines birthday party (16:9). Steps: tts (slow) -> retime -> data/html -> info -> audio -> mix -> render
set -e
cd /home/user/new/cb
if [ "$1" == "tts" ]; then SCRIPT=bday_script PFX=bday_ python3 tts.py; rm -f bday_timeline_raw.json bday_voice_raw.wav; SCRIPT=bday_script python3 sprites.py; fi
[ -f bday_timeline_raw.json ] || python3 retime.py bday_ '{"c[a-z]{3}_call": 1.4, "montage": 0.8, "sad_room": 0.6, "reveal_tls": 0.8, "title_card": 0.6}'
python3 mk_bday.py
PAGE=bday.html node render.js info 1920 1080 > bday_info.json 2>/dev/null
python3 bday_audio.py
ffmpeg -y -loglevel error -i bday_voice.wav -i bday_music.wav -i bday_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.6[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le bday_mix.wav
[ "$1" == "audio" ] && exit 0
END=$(python3 -c "import json;print(json.load(open('bday_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
TAG=bd16; K=${K:-4}; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt; mkdir -p seg
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  PAGE=bday.html node render.js frames 1920 1080 $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
  echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i bday_mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 9M -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart Philippines_Birthday_Party_16x9.mp4
echo ALLDONE
