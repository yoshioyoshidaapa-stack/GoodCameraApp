# サーボの「回る速さ」を、信号の長さごとに調べる。 止まる位置(STOP_US)から、少しずつ離しながら、5 秒ずつ回す。
# サーボの軸に、テープの小さな旗(目印)をつけて、5 秒間に何回まわったか、数える(または 遅い/ふつう/速い でもよい)。
# 回し始める 10 秒前から、画面でカウントダウンする。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_speed.py
# 実行(Windows): py -m mpremote connect COM5 run servo_speed.py
# 調べるサーボは GPIO26 につなぐ(PIN を 27 にすれば、GPIO27 = 左のサーボ)。
import time
import machine

PIN = 26
STOP_US = 1440  # 止まる信号の長さ(servo_sweep.py の結果)
OFFSETS = (0, -250, -200, -150, -100, 100, 150, 200, 250)  # 止まる長さからの差(マイクロ秒)。 マイナス = 短い信号。 最初の 0 は「ほんとうに止まるか」の確認(止まっていれば OK)
PAUSE_S = 10  # 次の試験までの待ち時間(秒)。 最後の COUNT_S 秒は、カウントダウン (10 なら、停止の直後から、カウントダウンが始まる)
COUNT_S = 10  # 回し始める何秒前から、カウントダウンするか
RUN_S = 5  # 回す時間(秒)


def countdown(n):
    for k in range(n, 0, -1):
        print("  開始まで あと %d 秒" % k)
        time.sleep(1)


pw = machine.PWM(machine.Pin(PIN), freq=50)
pw.duty_u16(0)  # 作った直後は、信号を出さない(これがないと、カウントダウン中にサーボがゆっくり回ることがある)
try:
    for i, off in enumerate(OFFSETS):
        us = STOP_US + off
        if i == 0:
            print("最初の試験: 差 %+d (信号 %d マイクロ秒)。 旗を見る準備をしてください" % (off, us))
        else:
            print("次の試験: 差 %+d (信号 %d マイクロ秒)" % (off, us))
        countdown(COUNT_S)
        print("開始！ 差 %+d (信号 %d マイクロ秒): %d 秒間 回ります。 回る回数を数えてください" % (off, us, RUN_S))
        pw.duty_u16(int(us * 65535 // 20000))
        time.sleep(RUN_S)
        pw.duty_u16(0)  # 止める
        print("停止。 結果をメモしてください (差 %+d)" % off)
        if i < len(OFFSETS) - 1:
            time.sleep(max(PAUSE_S - COUNT_S, 0))
finally:
    pw.duty_u16(0)
    print("done")
