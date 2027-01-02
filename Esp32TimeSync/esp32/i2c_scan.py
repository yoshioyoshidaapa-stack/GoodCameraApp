# I2C につながっている機器を探す試験。 HuskyLens2 は 0x50 のはず。
# 実行(Windows): py -m mpremote connect COM5 run i2c_scan.py
# SDA=D21(GPIO21), SCL=D22(GPIO22)。 入れ替えた場合(SDA と SCL が逆)も、調べる。
from machine import Pin, I2C
import time


def scan(sda, scl):
    i2c = I2C(0, sda=Pin(sda), scl=Pin(scl), freq=100000)
    time.sleep_ms(200)
    return i2c.scan()


print("ふつうの向き (SDA=21, SCL=22):", ["0x%02x" % a for a in scan(21, 22)])
print("逆の向き     (SDA=22, SCL=21):", ["0x%02x" % a for a in scan(22, 21)])
print("0x50 があれば HuskyLens2 と話せます。 空([])なら、何もつながっていません(線・電源・カメラの設定)。")
print("done")
