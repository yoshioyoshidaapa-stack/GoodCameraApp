# 距離センサーの、正しさを、定規で確かめる試験。
# 画面の指示にしたがって、箱や本を、センサーの前に、20cm、50cm、100cm の順に置く。
# 各場所で、10 秒の準備のあと、約 5 秒間、数字を集めて、「まんなかの値」を出す。
# 実行(Windows): py -m mpremote connect COM5 run sonar_accuracy.py
import time
import machine
import drive

trig = machine.Pin(drive.PIN_TRIG, machine.Pin.OUT)
echo = machine.Pin(drive.PIN_ECHO, machine.Pin.IN)
sonar = drive.Sonar(trig, echo, machine.time_pulse_us, time.sleep_us)

PLACES = (20, 50, 100)   # 置く場所(センチ)
READY_S = 10             # 置くための時間(秒)
SAMPLES = 15             # 測る回数

print("センサーの『前の面』から、板や箱の『表面』までを、定規で測って置いてください")
print("置くものは、平らで、センサーに、まっすぐ向いているもの(本、箱、壁など)")
for target in PLACES:
    print("")
    print("=== %d cm の所に、置いてください。 %d 秒後に、測ります ===" % (target, READY_S))
    for s in range(READY_S, 0, -1):
        print("  あと %d 秒" % s)
        time.sleep(1)
    print("  測っています(動かさないで)")
    vals = []
    nothing = 0
    for i in range(SAMPLES):
        d = sonar.measure()
        if d is None:
            nothing += 1
        else:
            vals.append(d)
        time.sleep_ms(300)
    vals.sort()
    if vals:
        mid = vals[len(vals) // 2]
        print("  置いた距離 %d cm → まんなかの値 %.1f cm (一番小さい %.1f / 一番大きい %.1f / 返事なし %d 回)" % (
            target, mid, vals[0], vals[-1], nothing))
    else:
        print("  置いた距離 %d cm → すべて返事なし" % target)
print("")
print("done")
