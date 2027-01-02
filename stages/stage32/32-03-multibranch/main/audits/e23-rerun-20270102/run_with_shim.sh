#!/bin/sh
# E23（次数 ≤5）の全段を、python-flint の代わりに shim/flint.py（独立に書いたボール算術）で回す。
# 使い方: このフォルダで sh run_with_shim.sh  （元のフォルダを作業用の場所に写してから回す）
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
SRC="$HERE/../../../MB104/route-E/slack0/rigorous-upto5-20261118"
WORK=$(mktemp -d)
cp "$SRC"/*.py "$SRC"/run_all.sh "$WORK"/
cp -r "$SRC"/inputs "$WORK"/
cd "$WORK"
PYTHONPATH="$HERE/shim" sh run_all.sh
python3 -I "$HERE/hurwitz_indep.py" "$WORK"
cp -r logs "$HERE/logs"
