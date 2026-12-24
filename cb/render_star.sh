#!/bin/bash
# chunked, resumable render of star.html -> The_Christmas_Star_That_Vanished_16x9.mp4
cd /home/user/new/cb; V=${1:-16x9}; if [ $V = 9x16 ]; then export D=seg/starv RW=1080 RH=1920 GW=900; else export D=seg/star RW=1920 RH=1080 GW=1600; fi; mkdir -p $D; FPS=24; END=$(python3 -c "import json;print(json.load(open('star_info.json'))['END'])"); NF=$(python3 -c "print(int($END*$FPS))"); C=240
one() { o=$D/$(printf %05d $1).mp4; [ -s $o ] && exit 0; b=$(( $1+$3 )); [ $b -gt $4 ] && b=$4; for k in 1 2 3; do FPS=24 node render3d.js frames $RW $RH $1 $b $o.tmp.mp4 > $o.log 2>&1 && grep -q SEGDONE $o.log && mv $o.tmp.mp4 $o && break; done; }
export -f one; seq 0 $C $((NF-1)) | xargs -P 4 -I{} bash -c "one {} x $C $NF"
n=$(ls $D/?????.mp4 | wc -l); [ $n -eq $(( (NF+C-1)/C )) ] || { echo "MISSING CHUNKS $n"; echo FIN; exit 1; }
ls $D/?????.mp4 | sed "s#$D/#file '#;s#\$#'#" > $D/list.txt
while [ ! -s star_mix.wav ]; do sleep 5; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/list.txt -i star_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart The_Christmas_Star_That_Vanished_$V.master.mp4 && echo OK; echo FIN
