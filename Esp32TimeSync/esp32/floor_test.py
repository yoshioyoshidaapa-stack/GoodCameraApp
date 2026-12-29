# 車体を、床に置いた状態で、サーボの力(速さ)を、だんだん強くして、どこから動き出すか調べる試験。
# 実行(Windows): py -m mpremote connect COM5 run floor_test.py
# 手順: 車体を、広い床に置く(壁や、机の端から、遠く)。 バッテリーの電源を入れておく。 止めたいとき: Control + C
# 各段階で「前進 3秒 → 止まる 2秒」を出す。 どの段階から動き出したか(または、ずっと動かないか)を、見る。
import time
import machine
import drive


def pwm(pin):
    p = machine.PWM(machine.Pin(pin), freq=50)
    p.duty_u16(0)
    return p


BOOSTS = (0, 40, 80, 120, 160, 220)  # いまの速さに、足す値(マイクロ秒)。 0 = いつもの速さ
sl = drive.SPEEDS_LEFT
sr = drive.SPEEDS_RIGHT
for b in BOOSTS:
    d = drive.Drive(pwm, speed=drive.SPEED_PLUS_US, speed_minus=drive.SPEED_MINUS_US,
                    speeds_left=(sl[0] + b, sl[1] + b), speeds_right=(sr[0] + b, sr[1] + b),
                    stop_left=drive.STOP_US_LEFT, stop_right=drive.STOP_US_RIGHT)
    d.enabled = True
    print("--- 足す値 +%d : 前進 3秒 ---" % b)
    d.command("forward")
    time.sleep(3)
    d.stop()
    print("    止まる 2秒")
    time.sleep(2)
print("done")
