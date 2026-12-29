#!/bin/bash
# kuyruktaki filmleri sirayla cizer (4 kopya calisir, kareleri paylasirlar)
cd /home/user/phravo-videos/cizgi_film; M=/tmp/claude-0/s/634759156093/scratchpad/mini
while [ ! -e $M/dur ]; do is=0
  for q in $(ls -tr $M/kuyruk); do n=$(ls $M/$q/exr 2>/dev/null | grep -cE "^[0-9]+\.exr(\.k)?$"); [ "$n" -ge 102 ] && continue; [ -e $M/$q/hata ] && continue
    is=1; nice -n 10 python3 mini/$q.py $M/$q/exr 1-204:2 450 4 > $M/$q/c$1.log 2>&1 || { sleep 1; [ $(ls $M/$q/exr/*.exr 2>/dev/null | wc -l) = 0 ] && touch $M/$q/hata; }; break; done
  [ $is = 0 ] && sleep 1; done
