#!/bin/bash
# Voice -> data -> soundtrack -> 9:16 render of the "flag that declares war" short.
# SKIP_TTS=1 reuses flip_voice.wav / flip_timeline.json.
set -e
cd "$(dirname "$0")"; mkdir -p seg shorts lines
[ -n "$SKIP_TTS" ] || SCRIPT=flip_script PFX=flip_ T0=0.05 NSP=1.1 python3 tts.py
python3 mk_flip_data.py
export PAGE=flip.html
node render.js info 1080 1920 > flip_info.json
END=$(python3 -c "import json;print(json.load(open('flip_info.json'))['END'])"); NF=$(python3 -c "print(int($END*30))")
# audio.py fades the music in/out; strip that so the short loops without a dip
python3 - <<'P'
import os
os.environ.update(INFO='flip_info.json',TLF='flip_timeline.json',OUTP='flip_',INTJSON='{"hook":1.0,"secret":0.6,"law":0.55,"hist":0.95,"ny":0.7,"fb":0.85,"out":1.0}')
s=open('audio.py').read()
for l in ['music *= np.minimum(1, np.arange(N) / (SR * .5))','music[fo:] *= np.linspace(1, 0, N - fo)']:
    assert l in s; s=s.replace(l,'')
exec(compile(s,'audio.py','exec'))
P
( ffmpeg -y -loglevel error -i flip_voice.wav -i flip_music.wav -i flip_sfx.wav -filter_complex "[0]aresample=44100,asplit=2[v][sc];[1]volume=0.34[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300[md];[v]highpass=f=60,acompressor=threshold=0.15:ratio=3:attack=5:release=80,equalizer=f=3000:t=q:w=1:g=2[vc];[2]volume=0.5[fx];[vc][md][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 -t $END -c:a pcm_s16le flip_mix.wav ) &
K=4; STEP=$(( (NF+K-1)/K )); rm -f seg/flip_* seg/flip.txt; pids=()
for i in $(seq 0 $((K-1))); do A=$((i*STEP)); B=$(( (i+1)*STEP )); [ $B -gt $NF ] && B=$NF
  node render.js frames 1080 1920 $A $B seg/flip_$i.mp4 > seg/flip_$i.log 2>&1 & pids+=($!)
  echo "file 'flip_$i.mp4'" >> seg/flip.txt; done
wait
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/flip.txt -i flip_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart shorts/Short_PH_War_Flag_9x16.mp4
echo DONE
