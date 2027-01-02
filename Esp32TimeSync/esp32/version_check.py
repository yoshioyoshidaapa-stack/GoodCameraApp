# 基板の中の drive.py が、最新版かを調べる。 最新版なら: 左の反転=False / 右の反転=True / 1回に回る時間=170
# 実行(Windows): py -m mpremote connect COM5 run version_check.py
import drive
print("左の反転 INVERT_LEFT  =", drive.INVERT_LEFT, "  (最新版は False)")
print("右の反転 INVERT_RIGHT =", drive.INVERT_RIGHT, " (最新版は True)")
print("1回に回る時間 TURN_MS =", drive.TURN_MS, "  (最新版は 170)")
print("done")
