# カメラ(HuskyLens2)との通信が、不安定なとき、通信の速さ(I2C の周波数)を変えて、何回成功するか調べる試験。
# 実行(Windows): py -m mpremote connect COM5 run knock_sweep.py   (カメラの電源を入れてから 30 秒待つ。 huskylens2.py が基板に入っている必要がある)
from machine import I2C, Pin
import time
import huskylens2 as hl

TRIES = 10
for freq in (100000, 50000, 20000):
    i2c = I2C(0, sda=Pin(21), scl=Pin(22), freq=freq)
    time.sleep_ms(300)
    cam = hl.HuskyLens2(i2c, timeout_ms=1500, retry=1)
    ok = 0
    for i in range(TRIES):
        try:
            if cam.knock(timeout_ms=1500):
                ok += 1
        except OSError as e:
            pass
        time.sleep_ms(300)
    print("速さ %6d Hz: %d 回中 %d 回 成功" % (freq, TRIES, ok))
print("done (成功が 10 回中 8 回以上の速さが、使える速さです)")
