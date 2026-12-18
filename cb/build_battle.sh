#!/bin/bash
# ASIA vs AFRICA countryball battle (9:16). Prereqs: models/ (Kokoro), sprites via mk_battle_sprites.py
set -e
cd /home/user/new/cb
[ -f battle_timeline.json ] || SCRIPT=battle_script PFX=battle_ T0=0.0 python3 tts.py
python3 -c "import json,battle_script as b;open('battle_data.js','w').write('window.DATA='+json.dumps(dict(tl=json.load(open('battle_timeline.json')),C=b.C,STATS={},ORDER=[]))+';')"
PAGE=battle.html node render.js info 1080 1920 > battle_info.json
python3 battle_audio.py
ffmpeg -y -loglevel error -i battle_voice.wav -i battle_music.wav -i battle_sfx.wav -filter_complex "[0]aresample=44100,volume=1.15,asplit=2[v][sc];[1]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300[md];[v]highpass=f=70,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2.5[vc];[2]volume=0.6[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le battle_mix.wav
END=$(python3 -c "import json;print(json.load(open('battle_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
mkdir -p seg; TAG=bat; K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/${TAG}_*.mp4 seg/${TAG}.txt
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  PAGE=battle.html node render.js frames 1080 1920 $A $B seg/${TAG}_$i.mp4 > seg/${TAG}_$i.log 2>&1 &
  echo "file '${TAG}_$i.mp4'" >> seg/${TAG}.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/${TAG}.txt -i battle_mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 18 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart "Asia_vs_Africa_Countryball_Battle_9x16.mp4"
echo ALLDONE
