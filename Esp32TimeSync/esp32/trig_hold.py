# Trig の線が、センサーまで届いているか、テスターで確かめるための試験。
# 約 15 秒間、GPIO14(Trig)を、「ずっと 3.3V」にする。 テスターで、US-015 の Trig の足と GND の足の間を測る。
# 実行(Windows): py -m mpremote connect COM5 run trig_hold.py
import time
import machine
import drive

trig = machine.Pin(drive.PIN_TRIG, machine.Pin.OUT)
trig.value(1)
print("GPIO%d を 3.3V にしました。 15 秒間、テスターで測ってください(約 3.3V になるはず)" % drive.PIN_TRIG)
for i in range(15, 0, -1):
    print("あと %d 秒" % i)
    time.sleep(1)
trig.value(0)
print("done (GPIO%d を 0V に戻しました)" % drive.PIN_TRIG)
