#!/bin/bash
cd /tmp/claude-0/s/391260482743/scratchpad/sessiz
rm -f seg*.mp4
N=4080; Q=1020
for k in 0 1 2 3; do node worker.js $((k*Q)) $(((k+1)*Q)) seg$k.mp4 & done
wait
printf "file 'seg0.mp4'\nfile 'seg1.mp4'\nfile 'seg2.mp4'\nfile 'seg3.mp4'\n" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video60.mp4
echo ALLDONE
