# サーボの「ゼロ合わせ」: 止まるはずの信号(1500マイクロ秒)を出し続ける。 サーボがゆっくり回るなら、
# サーボの裏にある小さなネジ(調整ネジ)を、細いドライバーで少しずつ回して、ぴたっと止まる所に合わせる。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_trim.py
# 実行(Windows): py -m mpremote connect COM5 run servo_trim.py
# 止めるとき: Control + C
import time
import machine

pins = (27, 26)
pwms = []
for p in pins:
    pw = machine.PWM(machine.Pin(p), freq=50)
    pw.duty_u16(int(1500 * 65535 // 20000))
    pwms.append(pw)
print("1500 マイクロ秒の信号を、GPIO27 と GPIO26 に出しています。サーボが止まるように、調整ネジを回す。")
try:
    while True:
        time.sleep(1)
finally:
    for pw in pwms:
        pw.duty_u16(0)
    print("stopped")
