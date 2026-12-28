#!/bin/bash
# son render iscisi. Is ekleme: echo "1-600" > $G/kuyruk/NN_film   (NN: sira). Biten is: $G/FILM/exr/*.exr, sonra video ve denetim raporu
cd /home/user/phravo-videos/cizgi_film; G=/tmp/claude-0/s/634759156093/scratchpad/gece
while [ ! -e $G/dur ]; do
  J=$(ls $G/kuyruk | grep -v '\.' | head -1); [ -z "$J" ] && { sleep 5; continue; }
  F=${J#*_}; R=$(cat $G/kuyruk/$J); mv $G/kuyruk/$J $G/kuyruk/$J.suruyor; mkdir -p $G/$F/exr; cp gece/$F.py $G/$F/render_edilen.py; echo "$(date +%H:%M) BASLADI $F $R" >> $G/gunluk.txt
  rm -f $G/$F/exr/*.k $G/$F/exr/gecici_*
  for i in 1 2 3 4; do nice -n 10 python3 gece/$F.py $G/$F/exr $R ${EN:-720} ${ORNEK:-3} > $G/$F/r$i.log 2>&1 & done; wait
  mv $G/kuyruk/$J.suruyor $G/kuyruk/$J.bitti; echo "$(date +%H:%M) KARELER BITTI $F $(ls $G/$F/exr/*.exr | wc -l) $(grep -hE 'Error' $G/$F/r*.log | grep -v CUEW | head -2)" >> $G/gunluk.txt
done
