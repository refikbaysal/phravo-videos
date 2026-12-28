#!/bin/bash
# onizleme foyu: bash onizle.sh FILM KARELER CIKTI.png [en=216] [ornek=2] [sutun=8]    ornek: bash onizle.sh kaktus1 1-600:12 $G/kaktus1/a.png
# her cagri kendi gecici klasorunu kullanir (kod degisince eski kare kalmaz)
cd /home/user/phravo-videos/cizgi_film; T=$(mktemp -d /tmp/claude-0/s/634759156093/scratchpad/gece/on_XXXX); mkdir -p $(dirname $3)
exec 9>/tmp/claude-0/s/634759156093/scratchpad/gece/onizle.kilit; flock -w 400 9   # ayni anda tek onizleme: son render ac kalmasin
for i in 1 2; do nice -n 3 timeout 280 python3 gece/$1.py $T $2 ${4:-216} ${5:-2} > $T/l$i.log 2>&1 & done; wait
grep -hE "Error|line [0-9]+, in" $T/l1.log | grep -v CUEW | tail -6
ls $T/*.exr >/dev/null 2>&1 && python3 son.py $T gece/$1.py sheet $3 ${6:-8} ${4:-216} && echo "tamam: $3 ($(ls $T/*.exr | wc -l) kare)"
rm -r $T
