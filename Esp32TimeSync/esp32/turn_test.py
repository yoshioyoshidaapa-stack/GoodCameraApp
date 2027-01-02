# 1回の「短い回転」で、車体が何度回るかを測る試験。(本番と同じ: 指示を出す → 決めた長さだけ待つ → 止める)
# 実行(Windows): py -m mpremote connect COM5 run turn_test.py
# 手順: 車体を床に置く。 サーボの電源(バッテリー)を入れておく。 上から、スマホのスロー動画(240)で、撮りながら実行する。
# 各時間で、「右に回す → 2 秒止まる」を 2 回。 時間が変わる前に、4 秒止まる。 止めるとき: Control + C
import time
import machine
import drive


def pwm(pin):
    p = machine.PWM(machine.Pin(pin), freq=50)
    p.duty_u16(0)
    return p


d = drive.Drive(pwm, speed=drive.SPEED_PLUS_US, speed_minus=drive.SPEED_MINUS_US,
                speeds_left=drive.SPEEDS_LEFT, speeds_right=drive.SPEEDS_RIGHT,
                stop_left=drive.STOP_US_LEFT, stop_right=drive.STOP_US_RIGHT,
                invert_left=drive.INVERT_LEFT, invert_right=drive.INVERT_RIGHT)
d.enabled = True
print("いまの設定: 探す TURN_MS = %d / 追う TRACK_TURN_MS = %d ミリ秒" % (drive.TURN_MS, drive.TRACK_TURN_MS))
print("3 秒後に始めます。 撮影を始めてください")
time.sleep(3)
try:
    for ms in (60, 80, 100, 120, 150):
        print("--- 右に %d ミリ秒 ×2回 ---" % ms)
        for i in range(2):
            d.command("right")
            time.sleep_ms(ms)
            d.stop()
            print("   回しました(%d ミリ秒)" % ms)
            time.sleep_ms(2000)
        time.sleep(2)
finally:
    d.stop()
    print("done (順番: 60, 80, 100, 120, 150 ミリ秒。 各 2 回)")
