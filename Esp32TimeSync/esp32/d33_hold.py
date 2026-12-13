# D33 のピンが、本当に GPIO33 か、テスターで確かめる試験。
# 約 15 秒間、GPIO33 を「ずっと 3.3V」にする。 テスター(直流電圧 DCV の 10)で、ESP32 の D33 のピンと GND のピンの間を測る。
# ※ 先に、US-015 の Echo の線を、はずしておくこと(センサーの出力とぶつからないように)。
# 実行(Windows): py -m mpremote connect COM5 run d33_hold.py
import time
import machine
import drive

p = machine.Pin(drive.PIN_ECHO, machine.Pin.OUT)
p.value(1)
print("GPIO%d を 3.3V にしました。 15 秒間、テスターで測ってください(約 3.3V になるはず)" % drive.PIN_ECHO)
for i in range(15, 0, -1):
    print("あと %d 秒" % i)
    time.sleep(1)
p.value(0)
print("done")
