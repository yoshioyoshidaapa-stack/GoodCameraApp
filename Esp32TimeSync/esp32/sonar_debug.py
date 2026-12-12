# 距離センサーが「返事なし」のときの、原因さがし。 約 6 秒間、Echo の線の様子を、くわしく出す。
# 実行(Windows): py -m mpremote connect COM5 run sonar_debug.py
import time
import machine
import drive

trig = machine.Pin(drive.PIN_TRIG, machine.Pin.OUT)
echo = machine.Pin(drive.PIN_ECHO, machine.Pin.IN)
trig.value(0)
time.sleep_ms(100)
print("Trig = GPIO%d, Echo = GPIO%d" % (drive.PIN_TRIG, drive.PIN_ECHO))
print("Echo の、ふだんの状態(0 が正常): %d" % echo.value())
for i in range(20):
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = machine.time_pulse_us(echo, 1, 30000)
    if t == -2:
        msg = "-2: 返事が、はじまる前に、時間切れ (センサーが、返事をしない)"
    elif t == -1:
        msg = "-1: 返事が、終わらない (Echo の線が、ずっと 1 のまま)"
    else:
        msg = "%d マイクロ秒 → %.1f cm (センサーは、動いている!)" % (t, t / 58.0)
    print("%2d: %s" % (i, msg))
    time.sleep_ms(300)
print("done")
