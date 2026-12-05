# サーボが「どの信号で止まり、どの信号で回るか」を調べる。 信号の長さを、少しずつ変えながら出す。
# 1回に 2 秒ずつ、1300 → 1700 マイクロ秒(20 きざみ)。 画面に出る数字と、サーボの様子(止まる/右に回る/左に回る)をメモする。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_sweep.py
# 実行(Windows): py -m mpremote connect COM5 run servo_sweep.py
# 調べる側のサーボは、GPIO26 につなぐ(下の PIN を 27 にすれば、GPIO27 = 左のサーボ を調べる)。
import time
import machine

PIN = 26
pw = machine.PWM(machine.Pin(PIN), freq=50)
try:
    for us in range(1300, 1701, 20):
        pw.duty_u16(int(us * 65535 // 20000))
        print(us)
        time.sleep(2)
finally:
    pw.duty_u16(0)
    print("done")
