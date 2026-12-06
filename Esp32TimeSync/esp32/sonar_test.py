# 前方の距離センサー(US-015 など)の動作確認。 約 18 秒間、0.3 秒ごとに、前にあるものまでの距離(センチ)を、画面に出す。
# センサーの前に、手や箱を置いて、近づけたり、遠ざけたりして、数字が変わるか見る。
# 実行(Mac):     python3 -m mpremote connect /dev/cu.usbserial-8340 run sonar_test.py
# 実行(Windows): py -m mpremote connect COM5 run sonar_test.py
import time
import machine
import drive

trig = machine.Pin(drive.PIN_TRIG, machine.Pin.OUT)
echo = machine.Pin(drive.PIN_ECHO, machine.Pin.IN)
sonar = drive.Sonar(trig, echo, machine.time_pulse_us, time.sleep_us)
print("Trig = GPIO%d, Echo = GPIO%d" % (drive.PIN_TRIG, drive.PIN_ECHO))
print("手を、センサーの前 10〜50cm で、近づけたり遠ざけたりしてください")
for i in range(60):
    d = sonar.measure()
    if d is None:
        print("%2d: 返事なし (遠い、または つながっていない)" % i)
    else:
        print("%2d: %5.1f cm %s" % (i, d, "<- 近い(止まる距離 %d cm より近い)" % drive.STOP_CM if d < drive.STOP_CM else ""))
    time.sleep_ms(300)
print("done")
