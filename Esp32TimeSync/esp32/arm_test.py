# 威嚇アーム(SG90 1個)の試験。 ★ 車輪は、浮かせるか、サーボの電源を外しておく。 アームは、まだ付けなくてよい(サーボだけで試せる)。
# 実行(Windows): py -m mpremote connect COM5 run arm_test.py
# 手順:
#  1) 最初の 12 秒は、アームのピンを、ずっと 3.3V にする。 テスターを、DCV の 10 にして、
#     「基板の D33 の文字のピン」と GND の間に当てる。 針が「2」と「4」の間なら、そのピンが、本当に GPIO25 (OK)。 0V なら、文字と違う。
#  2) そのあと、アームが、引っ込める角度 ←→ 振り出す角度 を、3 回、行き来する。 終わると、力を抜く。
import time
import machine
import drive

PIN = drive.PIN_ARM
REST = drive.ARM_REST_DEG
OUT = drive.ARM_OUT_DEG

print("アームのピン = GPIO%d (基板の文字は D33 のはず。 この基板は D33 と D25 が入れ替わっている)" % PIN)
print("引っ込める角度 = %d 度 / 振り出す角度 = %d 度" % (REST, OUT))
print("--- 1) 12 秒間、このピンを 3.3V にします。 テスターで、D33 の文字のピンと GND の間を測ってください ---")
p = machine.Pin(PIN, machine.Pin.OUT)
p.value(1)
for i in range(12, 0, -1):
    print("  あと %d 秒" % i)
    time.sleep(1)
p.value(0)

print("--- 2) アームを、3 回、振ります(サーボの電源が入っていることを、確かめてください) ---")
pwm = machine.PWM(machine.Pin(PIN), freq=50)


def go(deg):
    pwm.duty_u16(drive.Drive._duty(drive.arm_us(deg)))


go(REST)
time.sleep_ms(1000)
for n in range(3):
    print("  %d 回目: 振り出す" % (n + 1))
    go(OUT)
    time.sleep_ms(drive.ARM_STEP_MS + 200)
    print("  %d 回目: 引っ込める" % (n + 1))
    go(REST)
    time.sleep_ms(drive.ARM_STEP_MS + 200)
pwm.duty_u16(0)
pwm.deinit()
print("done (力を抜きました)")
