# 画面に「DR:」「L:」「R:」「距離」が出ない原因を、さがす試験。 main.py と同じ手順で、順番に、確かめて、失敗した所を、画面に出す。
# 実行(Windows): py -m mpremote connect COM5 run check_drive.py
import time
import machine

print("1) drive.py を読み込む")
try:
    import drive as drive_mod
    print("   OK")
except Exception as e:
    print("   失敗:", repr(e))
    raise SystemExit

print("2) サーボの準備(Drive を作る)")
try:
    def _pwm(pin):
        p = machine.PWM(machine.Pin(pin), freq=50)
        p.duty_u16(0)
        return p
    d = drive_mod.Drive(_pwm, speed=drive_mod.SPEED_PLUS_US, speed_minus=drive_mod.SPEED_MINUS_US,
                        speeds_left=drive_mod.SPEEDS_LEFT, speeds_right=drive_mod.SPEEDS_RIGHT,
                        stop_left=drive_mod.STOP_US_LEFT, stop_right=drive_mod.STOP_US_RIGHT)
    d.stop()
    print("   OK")
except Exception as e:
    print("   失敗:", repr(e))
    raise SystemExit

print("3) 偵察の計画(Planner)を作る")
try:
    pl = drive_mod.Planner()
    print("   OK")
except Exception as e:
    print("   失敗:", repr(e))

print("4) 距離センサーを作って、3回測る")
try:
    s = drive_mod.Sonar(machine.Pin(drive_mod.PIN_TRIG, machine.Pin.OUT), machine.Pin(drive_mod.PIN_ECHO, machine.Pin.IN),
                        machine.time_pulse_us, time.sleep_us)
    for i in range(3):
        print("   ", s.measure())
        time.sleep_ms(300)
except Exception as e:
    print("   失敗:", repr(e))

print("5) モード(鳥/顔)の記録を読む")
try:
    import os
    print("   ファイル:", os.listdir())
    for n in ("mode.txt", "mode"):
        try:
            print("   ", n, "=", open(n).read())
        except Exception:
            pass
except Exception as e:
    print("   失敗:", repr(e))
print("done")
