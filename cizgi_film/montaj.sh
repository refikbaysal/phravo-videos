#!/bin/bash
# kuyruk.sh bitirdikce filmi kendiliginden birlestirir (son.py + denetim.py). gunluk.txt'ye "MONTAJ BITTI film" yazar
cd /home/user/phravo-videos/cizgi_film; G=/tmp/claude-0/s/634759156093/scratchpad/gece
while [ ! -e $G/dur ]; do
  for j in $G/kuyruk/*.bitti; do [ -e "$j" ] || continue; b=$(basename $j .bitti); F=${b#*_}; [ -e $G/kuyruk/$b.montaj ] && continue
    ls $G/kuyruk | grep -qE "_$F(\.suruyor)?$" && continue
    touch $G/kuyruk/$b.montaj; bash birlestir.sh $F > $G/$F/montaj.log 2>&1; echo "$(date +%H:%M) MONTAJ BITTI $F $(du -m gece/$F.mp4 | cut -f1)MB" >> $G/gunluk.txt
  done; sleep 6
done
