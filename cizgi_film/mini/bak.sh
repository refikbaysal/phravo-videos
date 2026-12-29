#!/bin/bash
# bash mini/bak.sh FILM 1,20,45 [en=200]  -> $M/FILM/bak.png   (en fazla 16 kare)
cd /home/user/phravo-videos/cizgi_film; M=/tmp/claude-0/s/634759156093/scratchpad/mini/$1; mkdir -p $M; T=$(mktemp -d $M/on_XXXX)
timeout 110 python3 mini/$1.py $T $2 ${3:-200} 2 > $T.log 2>&1; grep -E "Error|line [0-9]+, in" $T.log | grep -v CUEW | tail -6
ls $T/*.exr >/dev/null 2>&1 && python3 son.py $T mini/$1.py sheet $M/bak.png 6 ${3:-200} && echo "tamam $M/bak.png"
rm -f $T/* $T.log; rmdir $T
