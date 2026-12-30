#!/bin/bash
# tira.sh epNN saida "t:fps" ... : uma linha de 12 quadros por trecho
ep=$1; out=$2; shift 2; n=0; in=""
for x in "$@"; do t=${x%%:*}; f=${x##*:}; ffmpeg -y -loglevel error -threads 1 -ss $t -i ${PALCO_RAIZ:-.}/$ep/video.mp4 -vf "fps=$f,scale=166:-1,tile=12x1" -frames:v 1 /tmp/t_$$_$n.png </dev/null & in="$in -i /tmp/t_$$_$n.png"; n=$((n+1)); done; wait
if [ $n = 1 ]; then f=$(echo $in | sed "s/^-i //"); ffmpeg -y -loglevel error -i $f $out; else ffmpeg -y -loglevel error $in -filter_complex vstack=$n $out; fi
