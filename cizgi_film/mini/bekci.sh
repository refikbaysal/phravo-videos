#!/bin/bash
# 102 cizimi biten filmi birlestirir + kontrol foyu
cd /home/user/phravo-videos/cizgi_film; M=/tmp/claude-0/s/634759156093/scratchpad/mini
while [ ! -e $M/dur ]; do for q in $(ls $M/kuyruk); do [ -e $M/$q/tamam ] && continue; [ "$(ls $M/$q/exr/ 2>/dev/null | grep -cE '^[0-9]+\.exr$')" = 102 ] || continue
  python3 mini/kur.py $q > $M/$q/kur.log 2>&1; ffmpeg -y -v error -i mini/$q.mp4 -vf "select='not(mod(n,12))',scale=180:-1,tile=9x2" -frames:v 1 $M/$q/son.png; touch $M/$q/tamam; done; sleep 2; done
