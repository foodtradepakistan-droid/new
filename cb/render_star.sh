#!/bin/bash
# chunked, resumable render of star.html -> The_Christmas_Star_That_Vanished_16x9.mp4
cd /home/user/new/cb; mkdir -p seg/star; FPS=24; END=$(python3 -c "import json;print(json.load(open('star_info.json'))['END'])"); NF=$(python3 -c "print(int($END*$FPS))"); C=240
one() { o=seg/star/$(printf %05d $1).mp4; [ -s $o ] && exit 0; b=$(( $1+$3 )); [ $b -gt $4 ] && b=$4; for k in 1 2 3; do FPS=24 GW=1600 node render3d.js frames 1920 1080 $1 $b $o.tmp.mp4 > $o.log 2>&1 && grep -q SEGDONE $o.log && mv $o.tmp.mp4 $o && break; done; }
export -f one; seq 0 $C $((NF-1)) | xargs -P 4 -I{} bash -c "one {} x $C $NF"
n=$(ls seg/star/?????.mp4 | wc -l); [ $n -eq $(( (NF+C-1)/C )) ] || { echo "MISSING CHUNKS $n"; echo FIN; exit 1; }
ls seg/star/?????.mp4 | sed "s#seg/star/#file '#;s#\$#'#" > seg/star/list.txt
while [ ! -s star_mix.wav ]; do sleep 5; done
ffmpeg -y -loglevel error -f concat -safe 0 -i seg/star/list.txt -i star_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart The_Christmas_Star_That_Vanished_16x9.mp4 && echo OK; echo FIN
