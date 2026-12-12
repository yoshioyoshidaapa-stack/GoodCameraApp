# Echo の線の様子を、テスターと画面の両方で、確かめる試験。 約 20 秒間、Trig を出し続ける。
# 1) テスター(直流電圧 DCV の 10): 赤い棒 = US-015 の Echo の足、黒い棒 = GND。 針が少しでも振れれば、センサーは返事をしている。
# 2) 画面: 「D33 が高く見えた回数」。 0 でなければ、返事が D33 まで届いている。
# 実行(Windows): py -m mpremote connect COM5 run echo_watch.py
import time
import machine
import drive

trig = machine.Pin(drive.PIN_TRIG, machine.Pin.OUT)
echo = machine.Pin(drive.PIN_ECHO, machine.Pin.IN)
trig.value(0)
time.sleep_ms(100)
print("20 秒間、センサーを動かします。 テスターで Echo の足を測ってください")
total = 0
for i in range(200):
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    hi = 0
    t0 = time.ticks_us()
    while time.ticks_diff(time.ticks_us(), t0) < 40000:
        if echo.value():
            hi += 1
    total += hi
    if i % 20 == 0:
        print("%3d 回目: D33 が高く見えた回数 = %d" % (i, hi))
    time.sleep_ms(60)
print("合計 = %d  (0 なら、D33 には、返事が届いていない)" % total)
print("done")
