#!/bin/sh
# Usage: sh run_demo.sh [a1000|c1200|-A1000|-C1200] [variant ...]
# Runs every HGNetV2 variant (or the listed ones) on ../../test_data/sample.jpg,
# prints top-5 and post-warmup timing medians, writes ../../test_data/<variant>_inferresult.jpg
# (or <variant>-a1000_inferresult.jpg on a1000).
set -e
cd "$(dirname "$0")"
CHIP=$(echo "${1:-c1200}" | tr '[:upper:]' '[:lower:]' | sed 's/^-//')
[ $# -gt 0 ] && shift
case "$CHIP" in
  a1000|c1200) ;;
  *) echo "usage: sh run_demo.sh [a1000|c1200] [variant ...]" >&2; exit 1 ;;
esac
if [ -n "${BSNN_ROOT:-}" ]; then
  export LD_LIBRARY_PATH="$BSNN_ROOT/lib:$LD_LIBRARY_PATH"
fi
M=../../model/$CHIP
BIN=build-$CHIP
SUFFIX=""
[ "$CHIP" = "a1000" ] && SUFFIX="-a1000"
VARIANTS=${*:-"hgnetv2-b0-cls hgnetv2-b1-cls hgnetv2-b2-cls hgnetv2-b3-cls hgnetv2-b4-cls hgnetv2-b5-cls hgnetv2-b6-cls"}
for v in $VARIANTS; do
  echo "== $v ($CHIP)"
  "./$BIN/hgnetv2_cls" -i ../../test_data/sample.jpg -m "$M/$v-$CHIP/$v.meta" \
    -o "../../test_data/${v}${SUFFIX}_inferresult.jpg" -w 10 -l 50
done
