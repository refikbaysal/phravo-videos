#!/bin/sh
# One command: "It's no use + -ing" (Chalkboard, vertical 1080x1920, 30 fps)
# Steps: fonts, voice, events, mix, picture, master, reading-time check, subtitles, poster.
# Needs the Lemo-Opuscar library with the core, voice and music tiers (setup.sh deps voice music).
set -e
LIB=${LIB:-/root/lemo-opuscar}
HERE=$(cd "$(dirname "$0")" && pwd)
export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the library folder"; exit 1; }
PY="$LIB/.venv/bin/python"; NAME=test-no-use; FPS=30; SIZE=1080x1920; FRAME=16.5
cd "$LIB"
# fonts: single-line EMS fonts for the chalk (OFL); the Turkish subtitle face (Source Sans 3, OFL) is a subset in fonts/sub.woff2
EMS=https://gitlab.com/oskay/svg-fonts/-/raw/master/fonts/EMS
for f in EMSDelight EMSCasualHand; do [ -f "$HERE/fonts/$f.svg" ] || curl -sfL -o "$HERE/fonts/$f.svg" "$EMS/$f.svg"; done
# voice (edge-tts, online); tools/tts_proxy.py lets edge-tts trust SSL_CERT_FILE behind a TLS-inspecting proxy
[ -f "$HERE/vo/dur.json" ] || "$PY" "$HERE/tools/tts_proxy.py" core/tts/tts_zh.py "$HERE/lines.json" "$HERE/vo" --rate +5%
node core/render/events.mjs "$HERE" --size $SIZE
"$PY" "$HERE/audio.py"
node core/render/video.mjs "$HERE" --fps $FPS --workers 3 --size $SIZE --out "$HERE/out/video.mp4"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/mix.wav" "$HERE/$NAME.mp4" $FPS 1
node core/render/readcheck.mjs "$HERE" --size $SIZE > "$HERE/out/readcheck.txt" && echo "readcheck ok" || { tail -20 "$HERE/out/readcheck.txt"; exit 1; }
"$PY" "$HERE/tools/srt.py" "$HERE/subtitles_tr.srt"
node core/render/still.mjs "$HERE" $FRAME --q nosubs --size $SIZE --out "$HERE/out" --prefix poster_
cp "$HERE/out/poster_$FRAME.jpg" "$HERE/poster.jpg"
echo "done: $HERE/$NAME.mp4"
