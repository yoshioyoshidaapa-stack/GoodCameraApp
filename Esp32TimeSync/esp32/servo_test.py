# サーボの試験: 基板につないだサーボが、正しく回るか確かめる。HuskyLens2 は、つながなくてよい。
# 実行(Mac): python3 -m mpremote connect /dev/cu.usbserial-8340 run servo_test.py
# 止めたいとき: Control + C (止まります)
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
try:
    for cmd in ("stop", "forward", "stop", "left", "stop", "right", "stop"):
        print(cmd)
        d.command(cmd)
        time.sleep(2)
finally:
    d.stop()
    print("done")
