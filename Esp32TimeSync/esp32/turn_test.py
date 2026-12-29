# 探すときの「1回に回る時間」で、車体が何度回るかを測る試験。
# 実行(Windows): py -m mpremote connect COM5 run turn_test.py
# 手順: 車体を床に置き、車体の向きを、床にテープなどで印をつけておく。 バッテリーの電源を入れておく。
# 各時間で、「右に回る(2回続けて)→ 止まる 4秒」を出す。 そのたびに、車体が何度回ったか(2回分)を、分度器などで見る。 止めるとき: Control + C
import time
import machine
import drive


def pwm(pin):
    p = machine.PWM(machine.Pin(pin), freq=50)
    p.duty_u16(0)
    return p


d = drive.Drive(pwm, speed=drive.SPEED_PLUS_US, speed_minus=drive.SPEED_MINUS_US,
                speeds_left=drive.SPEEDS_LEFT, speeds_right=drive.SPEEDS_RIGHT,
                stop_left=drive.STOP_US_LEFT, stop_right=drive.STOP_US_RIGHT)
d.enabled = True
print("いまの設定: TURN_MS = %d ミリ秒" % drive.TURN_MS)
try:
    for ms in (100, 150, 200, 300):
        print("--- 右に %d ミリ秒 ×2回 (止まる間は 0.5 秒) ---" % ms)
        for i in range(2):
            d.command("right")
            time.sleep_ms(ms)
            d.stop()
            time.sleep_ms(500)
        print("    止まりました。 何度回ったか、見てください (4 秒)")
        time.sleep(4)
finally:
    d.stop()
    print("done")
