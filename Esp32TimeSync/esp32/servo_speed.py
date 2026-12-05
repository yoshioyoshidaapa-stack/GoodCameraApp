# サーボの「回る速さ」を、信号の長さごとに調べる。 止まる位置(STOP_US)から、少しずつ離しながら、5 秒ずつ回す。
# サーボの軸に、テープの小さな旗(目印)をつけて、5 秒間に何回まわったか、数える(または 遅い/ふつう/速い でもよい)。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_speed.py
# 実行(Windows): py -m mpremote connect COM5 run servo_speed.py
# 調べるサーボは GPIO26 につなぐ(PIN を 25 にすれば、GPIO25)。
import time
import machine

PIN = 26
STOP_US = 1440  # 止まる信号の長さ(servo_sweep.py の結果)
OFFSETS = (-250, -200, -150, -100, 100, 150, 200, 250)  # 止まる長さからの差(マイクロ秒)。 マイナス = 短い信号
PAUSE_S = 60  # 次の試験までの待ち時間(秒)。 結果をメモする時間

pw = machine.PWM(machine.Pin(PIN), freq=50)
try:
    for off in OFFSETS:
        us = STOP_US + off
        print("差 %+d  (信号 %d マイクロ秒): 5 秒間 回します。 回る回数を数えてください" % (off, us))
        pw.duty_u16(int(us * 65535 // 20000))
        time.sleep(5)
        pw.duty_u16(0)  # 止める
        print("  停止。 次まで %d 秒 (結果をメモしてください)" % PAUSE_S)
        time.sleep(PAUSE_S)
finally:
    pw.duty_u16(0)
    print("done")
