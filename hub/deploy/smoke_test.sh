#!/bin/sh
# Usage: sh smoke_test.sh https://mepco.intranet.siliconsetu.in
# Checks every page and the public API through nginx. Prints OK or FAIL per line.
B="${1:-https://mepco.intranet.siliconsetu.in}"
for p in / /host /board /scores /ask /qboard /qhost /qrcode.js /api/activities /api/questions /api/info /api/standings; do
  c=$(curl -s -o /dev/null -w '%{http_code}' "$B$p")
  [ "$c" = 200 ] && echo "OK   $c $p" || echo "FAIL $c $p"
done
echo "Board QR points to: $(curl -s "$B/api/info")"
c=$(curl -s -o /dev/null -w '%{http_code}' "$B/api/questions.csv"); [ "$c" = 404 ] && echo "OK   CSV refused without PIN" || echo "FAIL CSV without PIN gave $c"
