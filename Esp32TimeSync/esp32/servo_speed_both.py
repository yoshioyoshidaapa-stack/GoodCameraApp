# 左(GPIO27)と右(GPIO26)のサーボを、「同時に」、同じ信号の差で回して、速さを調べる。
# 実際に、クローラーで 2 個を同時に動かす状態と、同じ条件で測れる。
# 動画を撮る: 2 つの車輪(それぞれに、旗)と、「27」「26」と書いた紙を、同じ画面に入れる。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_speed_both.py
# 実行(Windows): py -m mpremote connect COM5 run servo_speed_both.py
# 止めるとき: Control + C
import time
import machine

PIN_L = 27
PIN_R = 26
STOP_US = 1500  # 止まる信号の長さ。 調整ネジで、止まる位置を 1500 に合わせたあとの測定用(合わせる前の測定では、1440 だった)
OFFSETS = (0, -70, -100, -130, -160, 70, 100, 130, 160)  # 止まる長さからの差(マイクロ秒)。 マイナス = 短い信号。 0 は「止まるか」の確認
COUNT_S = 10  # 回し始める何秒前から、カウントダウンするか
RUN_S = 5  # 回す時間(秒)


def countdown(n):
    for k in range(n, 0, -1):
        print("  開始まで あと %d 秒" % k)
        time.sleep(1)


pwl = machine.PWM(machine.Pin(PIN_L), freq=50)
pwr = machine.PWM(machine.Pin(PIN_R), freq=50)
pwl.duty_u16(0)  # 作った直後は、信号を出さない
pwr.duty_u16(0)
try:
    for i, off in enumerate(OFFSETS):
        us = STOP_US + off
        print("%s: 差 %+d (信号 %d マイクロ秒) を 左(27)と右(26)の両方に 出します" % ("最初の試験" if i == 0 else "次の試験", off, us))
        countdown(COUNT_S)
        print("開始！ 差 %+d: %d 秒間 回ります" % (off, RUN_S))
        d = int(us * 65535 // 20000)
        pwl.duty_u16(d)
        pwr.duty_u16(d)
        time.sleep(RUN_S)
        pwl.duty_u16(0)
        pwr.duty_u16(0)
        print("停止 (差 %+d)" % off)
finally:
    pwl.duty_u16(0)
    pwr.duty_u16(0)
    print("done")
