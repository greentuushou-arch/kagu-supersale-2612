#!/bin/sh
# 使い方: sh export.sh  (banner/ で実行) → 1600x900 / 1600x311 のJPG
C="/c/Program Files/Google/Chrome/Application/chrome.exe"
D=$(cd "$(dirname "$0")" && pwd -W)
for s in 900 311; do
  "$C" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=5000 \
    --window-size=1600,$s --screenshot="$D/tmp-$s.png" "file:///$D/banner.html?s=$s" 2>/dev/null
  python -I -c "from PIL import Image;Image.open(r'$D/tmp-$s.png').convert('RGB').save(r'$D/kagu-supersale-1600x$s.jpg',quality=92)"
  rm -f "$D/tmp-$s.png"
done
# 2000x1125（1600x900を1.25倍で書き出し）
"$C" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1.25 --virtual-time-budget=5000 \
  --window-size=1600,900 --screenshot="$D/tmp-2000.png" "file:///$D/banner.html?s=900" 2>/dev/null
python -I -c "from PIL import Image;Image.open(r'$D/tmp-2000.png').convert('RGB').save(r'$D/kagu-supersale-2000x1125.jpg',quality=92)"
rm -f "$D/tmp-2000.png"
# 正方形 2000x2000（ユーザー作の横長デザインを正方形に組み直したもの）
"$C" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=5000 \
  --window-size=2000,2000 --screenshot="$D/tmp-sq.png" "file:///$D/square.html" 2>/dev/null
python -I -c "from PIL import Image;Image.open(r'$D/tmp-sq.png').convert('RGB').save(r'$D/kagu-supersale-2000x2000.jpg',quality=92)"
rm -f "$D/tmp-sq.png"
