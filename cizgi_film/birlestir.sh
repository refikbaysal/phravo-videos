#!/bin/bash
# kareler + ses -> gece/FILM.mp4 + denetim raporu: bash birlestir.sh FILM
cd /home/user/phravo-videos/cizgi_film; G=/tmp/claude-0/s/634759156093/scratchpad/gece/$1
python3 gece/ses_$1.py $G/ses.wav && ffmpeg -y -v error -i $G/ses.wav -af "aresample=192000,alimiter=limit=0.62:level=false:attack=2:release=60,aresample=48000" $G/ses2.wav && nice -n 5 python3 son.py $G/exr gece/$1.py video gece/$1.mp4 $G/ses2.wav 21 && python3 denetim.py gece/$1.mp4 gece/$1.py $G/d | tee $G/rapor.txt
