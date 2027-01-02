# パソコンの Python で動かす試験:  python3 test_drive.py
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "Esp32TimeSync", "esp32"))
import drive


class FakePwm:
    def __init__(self, pin):
        self.pin = pin
        self.duty = None

    def duty_u16(self, v):
        self.duty = v


class FakeHusky:
    def __init__(self, ready=True, holding=False, faces=1, x=320, w=50):
        self.ready = ready
        self.holding = holding
        self.faces = faces
        self.first = {"x": x, "w": w} if faces else None

    def is_ready(self):
        return self.ready


def test_decide():
    assert drive.decide(320, 50) == "forward"
    assert drive.decide(220, 50) == "forward", "中央の幅の端は、まだ中央"
    assert drive.decide(420, 50) == "forward"
    assert drive.decide(219, 50) == "left", "左寄り"
    assert drive.decide(421, 50) == "right", "右寄り"
    assert drive.decide(0, 50) == "left"
    assert drive.decide(640, 50) == "right"
    assert drive.decide(320, 320) == "stop", "近づいたら止まる"
    assert drive.decide(None) == "stop"


def test_wheel_signs_turn_in_place():
    assert drive.wheel_signs("forward") == (1, 1)
    assert drive.wheel_signs("left") == (-1, 1)
    assert drive.wheel_signs("right") == (1, -1)
    assert drive.wheel_signs("stop") == (0, 0)


def test_pulse_us():
    assert drive.pulse_us(0, False) == 0, "止めるときは、信号を出さない"
    assert drive.pulse_us(1, False, speed=100, stop=1500) == 1600
    assert drive.pulse_us(-1, False, speed=100, stop=1500) == 1400
    assert drive.pulse_us(1, True, speed=100, stop=1500) == 1400, "反転"


def test_drive_commands_and_safety():
    made = []

    def factory(pin):
        p = FakePwm(pin)
        made.append(p)
        return p

    d = drive.Drive(factory, pin_left=25, pin_right=26, invert_left=False, invert_right=True, speed=100, stop=1500)
    L, R = made
    assert (L.pin, R.pin) == (25, 26)
    assert L.duty == 0 and R.duty == 0, "最初は止まっている"
    d.command("forward")
    assert L.duty == 0 and R.duty == 0, "入り切りが「切」なら、動かない"
    assert d.toggle() is True
    d.command("forward")
    assert L.duty == drive.Drive._duty(1600), L.duty
    assert R.duty == drive.Drive._duty(1400), "右は反転: 前進でも信号は逆"
    d.command("left")
    assert L.duty == drive.Drive._duty(1400) and R.duty == drive.Drive._duty(1400)
    d.command("right")
    assert L.duty == drive.Drive._duty(1600) and R.duty == drive.Drive._duty(1600)
    d.command("forward")
    assert d.toggle() is False
    assert L.duty == 0 and R.duty == 0, "切にしたら、すぐ止まる"
    d.command("forward")
    assert L.duty == 0 and R.duty == 0


def test_track_when_bird_visible():
    pl = drive.Planner()
    assert pl.update(None, 0, "stop") == "stop"
    assert pl.update(FakeHusky(ready=False), 0, "forward") == "stop", "つながっていないときは止まる"
    assert pl.update(FakeHusky(x=320), 0, "stop") == "forward"
    assert pl.update(FakeHusky(x=100), 0, "stop") == "left"
    assert pl.update(FakeHusky(x=600), 0, "stop") == "stop", "回した直後は、止まって、新しい結果を待つ"
    assert pl.update(FakeHusky(x=600), 2000, "stop") == "right"
    assert pl.update(FakeHusky(x=600, w=400), 0, "stop") == "stop", "近いので止まる"
    assert pl.update(FakeHusky(holding=True, x=100), 0, "right") == "stop", "近くて止まっていた直後に検出が途切れたら、止まったまま"
    assert pl.update(FakeHusky(x=600), 4000, "stop") == "right"
    assert pl.update(FakeHusky(holding=True, x=100), 4100, "right") == "stop", "検出が途切れた間は、今の判定(右)のまま、回した直後は止まって待つ"
    assert not pl.scouting


def test_track_turns_in_short_pulses():
    pl = drive.Planner(track_turn_ms=150, track_look_ms=1100)
    bird = FakeHusky(x=600)
    assert pl.update(bird, 0, "stop") == "right", "中央からずれたら、すぐ回し始める"
    assert pl.pulse_ms == 150, "回す長さは、ぴったり 150ms(main.py が測って止める)"
    pl.pulse_ms = 0  # main.py が、止めたあと、0 に戻す
    assert pl.update(bird, 200, "stop") == "stop", "止まって、新しい結果を待つ"
    assert pl.update(bird, 1099, "stop") == "stop"
    assert pl.pulse_ms == 0
    assert pl.update(bird, 1100, "stop") == "right", "待ったあと、また少し回す"
    assert pl.pulse_ms == 150
    pl.pulse_ms = 0
    assert pl.update(FakeHusky(x=320), 1300, "stop") == "forward", "中央に来たら、止まって見ずに、すぐ前進"
    assert pl.pulse_ms == 0
    assert pl.update(FakeHusky(x=100), 1400, "forward") == "left", "また外れたら、すぐ回す(向きも変わる)"
    assert pl.pulse_ms == 150


def test_wait_then_scout_after_losing_bird():
    pl = drive.Planner(lost_ms=3000, turn_ms=500, look_ms=1000, steps=3, forward_ms=2000)
    pl.update(FakeHusky(x=600), 0, "stop")  # 右寄りに見えていた
    none = FakeHusky(faces=0)
    assert pl.update(none, 100, "stop") == "stop", "見失った直後は、止まって待つ"
    assert pl.update(none, 2900, "stop") == "stop"
    assert not pl.scouting
    assert pl.update(none, 3000, "stop") == "right", "待ったあと、最後に見えた側(右)へ回し始める"
    assert pl.pulse_ms == 500, "回す長さは、ぴったり 500ms(main.py が測って止める)"
    pl.pulse_ms = 0
    assert pl.scouting
    assert pl.update(none, 3400, "stop") == "stop", "回したら、止まって見る"
    assert pl.update(none, 3999, "stop") == "stop"
    assert pl.update(none, 4000, "stop") == "right", "見終わったら、また少し回す"
    assert pl.pulse_ms == 500
    pl.pulse_ms = 0
    t = 4000
    out = []
    for _ in range(80):  # 回す→見る を繰り返す: 3回目の見終わりで前進
        t += 100
        out.append(pl.update(none, t, "x"))
    assert "forward" in out, "1周しても見つからなければ、前進する"
    k = out.index("forward")
    assert "left" not in out, "回す向きは、変わらない"
    assert out[k:k + 19].count("forward") >= 18, "前進は、決めた時間(2秒)続く"


def test_bird_found_while_scouting_returns_to_tracking():
    pl = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=1000, steps=3, forward_ms=2000)
    pl.update(FakeHusky(x=100), 0, "stop")
    none = FakeHusky(faces=0)
    assert pl.update(none, 1000, "stop") == "left", "最後に左寄りで見えたので、左へ回る"
    assert pl.scouting
    assert pl.update(FakeHusky(x=330), 1100, "left") == "forward", "見つけたら、すぐ追いかける"
    assert not pl.scouting
    assert pl.update(none, 1200, "forward") == "stop", "また見失ったら、待つところから"


def test_scouting_stops_when_not_connected():
    pl = drive.Planner(lost_ms=1000)
    none = FakeHusky(faces=0)
    pl.update(none, 0, "stop")
    assert pl.update(none, 1000, "stop") == "right"
    assert pl.update(FakeHusky(ready=False), 1100, "right") == "stop"
    assert not pl.scouting
    assert pl.update(none, 1200, "stop") == "stop", "つながり直したら、また待ってから探す"


def test_wheel_signs_back():
    assert drive.wheel_signs("back") == (-1, -1)


def test_sonar_measure():
    class Pin:
        def __init__(self):
            self.log = []

        def value(self, v=None):
            self.log.append(v)

    sleeps = []
    pin = Pin()
    s = drive.Sonar(pin, object(), lambda echo, level, timeout: 580, lambda us: sleeps.append(us))
    assert abs(s.measure() - 10.0) < 1e-6, "580 マイクロ秒 = 10 cm"
    assert pin.log == [0, 1, 0] and sleeps == [2, 10]
    s2 = drive.Sonar(Pin(), object(), lambda *a: -2, lambda us: None)
    assert s2.measure() is None, "返事がなければ None"
    s3 = drive.Sonar(Pin(), object(), lambda *a: None, lambda us: None)
    assert s3.measure() is None


def _scout_to_forward(pl, none, start=1000):
    """見失ってから、偵察の「前進」に入るところまで時間を進める。(時刻, 最後の動き) を返す。"""
    t = start
    cmd = "stop"
    for _ in range(400):
        cmd = pl.update(none, t, cmd)
        if cmd == "forward":
            return t, cmd
        t += 100
    raise AssertionError("前進に入らない")


def test_avoid_wall_while_scouting_forward():
    pl = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=500, steps=2, forward_ms=5000,
                       stop_cm=25, confirm_n=2, back_ms=1000, avoid_turn_ms=1000)
    pl.update(FakeHusky(x=100), 0, "stop")  # 左寄りで見えていた -> side = -1(左)
    none = FakeHusky(faces=0)
    t, _ = _scout_to_forward(pl, none)
    assert pl.update(none, t + 100, "forward", 100) == "forward", "遠いうちは、前進を続ける"
    assert pl.update(none, t + 200, "forward", 20) == "forward", "1回だけ近くても、まだ前進(ノイズ対策)"
    assert pl.update(none, t + 300, "forward", 20) == "back", "続けて近い: 下がる"
    assert pl.avoiding
    assert pl.update(none, t + 800, "back", 20) == "back"
    assert pl.update(none, t + 1300, "back", 40) == "right", "下がったあと、壁から離れる向き(さっきと逆の右)へ回る"
    assert pl.update(none, t + 2000, "right", 40) == "right"
    assert pl.update(none, t + 2400, "right", 100) == "stop", "回り終わって、前が空いたら、止まって見る(偵察を再開)"
    assert not pl.avoiding


def test_default_stop_distance_is_5cm():
    assert drive.STOP_CM == 5
    pl = drive.Planner(confirm_n=2)
    pl.update(FakeHusky(x=320), 0, "stop", 20)
    pl.update(FakeHusky(x=320), 100, "forward", 20)
    assert pl.update(FakeHusky(x=320), 200, "forward", 20) == "forward", "20cm は、もう近くない(5cm より遠い)"
    pl.update(FakeHusky(x=320), 300, "forward", 4)
    assert pl.update(FakeHusky(x=320), 400, "forward", 4) == "stop", "4cm が続けて 2 回なら、止まる"


def test_avoid_keeps_turning_until_clear_but_not_forever():
    pl = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=500, steps=2, forward_ms=5000,
                       stop_cm=25, confirm_n=2, back_ms=1000, avoid_turn_ms=1000, clear_cm=60, avoid_turn_max_ms=4000)
    pl.update(FakeHusky(x=100), 0, "stop")
    none = FakeHusky(faces=0)
    t, _ = _scout_to_forward(pl, none)
    pl.update(none, t + 100, "forward", 20)
    assert pl.update(none, t + 200, "forward", 20) == "back"
    assert pl.update(none, t + 1300, "back", 40) == "right"
    assert pl.update(none, t + 2500, "right", 40) == "right", "最低時間をすぎても、前がまだ近い(40cm)間は回り続ける"
    assert pl.update(none, t + 3200, "right", 70) == "stop", "前が空いたら(70cm)、やめる"
    pl2 = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=500, steps=2, forward_ms=5000, confirm_n=2, stop_cm=25,
                        back_ms=1000, avoid_turn_ms=1000, clear_cm=60, avoid_turn_max_ms=4000)
    pl2.update(FakeHusky(x=100), 0, "stop")
    t, _ = _scout_to_forward(pl2, none)
    pl2.update(none, t + 100, "forward", 20)
    pl2.update(none, t + 200, "forward", 20)
    pl2.update(none, t + 1300, "back", 40)
    assert pl2.update(none, t + 3000, "right", 40) == "right"
    assert pl2.update(none, t + 5400, "right", 40) == "stop", "出口が見つからなくても、上限(4秒)で止まって見る"


def test_no_sensor_means_no_avoidance():
    pl = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=500, steps=2, forward_ms=1000)
    pl.update(FakeHusky(x=100), 0, "stop")
    none = FakeHusky(faces=0)
    t, _ = _scout_to_forward(pl, none)
    for k in range(1, 5):
        assert pl.update(none, t + k * 100, "forward", None) == "forward", "距離センサーがなければ、壁よけはしない"


def test_tracking_forward_stops_when_wall_ahead():
    pl = drive.Planner(stop_cm=25, confirm_n=2)
    bird = FakeHusky(x=320)
    assert pl.update(bird, 0, "stop", 100) == "forward"
    assert pl.update(bird, 100, "forward", 20) == "forward"
    assert pl.update(bird, 200, "forward", 20) == "stop", "鳥は前だが、手前が近い: 止まる"
    assert pl.update(FakeHusky(x=100), 300, "stop", 20) == "left", "回るのは、壁が近くてもできる"
    assert pl.update(bird, 400, "stop", 100) == "forward", "壁が遠のけば、また前進"


def test_rear_sensor_stops_backing_up():
    pl = drive.Planner(lost_ms=1000, turn_ms=500, look_ms=500, steps=2, forward_ms=5000,
                       stop_cm=25, confirm_n=2, back_ms=1000, avoid_turn_ms=1000)
    pl.update(FakeHusky(x=100), 0, "stop")
    none = FakeHusky(faces=0)
    t, _ = _scout_to_forward(pl, none)
    pl.update(none, t + 100, "forward", 20)
    assert pl.update(none, t + 200, "forward", 20) == "back"
    assert pl.update(none, t + 400, "back", 20, rear=False) == "back", "後ろが空いていれば、下がり続ける"
    assert pl.update(none, t + 500, "back", 20, rear=True) == "right", "後ろに物があれば、すぐ下がるのをやめて、回る(向きは、毎回入れ替わる)"


def test_per_wheel_stop_length():
    made = []

    def factory(pin):
        p = FakePwm(pin)
        made.append(p)
        return p

    d = drive.Drive(factory, pin_left=25, pin_right=26, invert_left=False, invert_right=True,
                    speed=100, stop=1500, stop_left=1480, stop_right=1420)
    L, R = made
    d.enabled = True
    d.command("forward")
    assert L.duty == drive.Drive._duty(1580), "左は、止まる長さ 1480 を基準に +100"
    assert R.duty == drive.Drive._duty(1320), "右は、止まる長さ 1420 を基準に、反転して -100"


def test_asymmetric_speed_offsets():
    assert drive.pulse_us(1, False, speed=120, stop=1440, speed_minus=100) == 1560, "長い側は +120"
    assert drive.pulse_us(-1, False, speed=120, stop=1440, speed_minus=100) == 1340, "短い側は -100"
    assert drive.pulse_us(1, True, speed=120, stop=1440, speed_minus=100) == 1340, "反転すると、短い側"
    made = []

    def factory(pin):
        p = FakePwm(pin)
        made.append(p)
        return p

    d = drive.Drive(factory, invert_left=False, invert_right=True, speed=120, speed_minus=100, stop=1440,
                    stop_left=1440, stop_right=1440)
    L, R = made
    d.enabled = True
    d.command("forward")
    assert L.duty == drive.Drive._duty(1560) and R.duty == drive.Drive._duty(1340)


def test_per_servo_speed_offsets():
    made = []

    def factory(pin):
        p = FakePwm(pin)
        made.append(p)
        return p

    d = drive.Drive(factory, invert_left=False, invert_right=True, stop=1440, stop_left=1440, stop_right=1440,
                    speeds_left=(112, 116), speeds_right=(120, 100))
    L, R = made
    d.enabled = True
    d.command("forward")
    assert L.duty == drive.Drive._duty(1440 + 112), "左は 長い側の差 +112"
    assert R.duty == drive.Drive._duty(1440 - 100), "右は 反転して 短い側の差 -100"
    d.command("back")
    assert L.duty == drive.Drive._duty(1440 - 116) and R.duty == drive.Drive._duty(1440 + 120)


class FakeSnapHusky(FakeHusky):
    def __init__(self, **kw):
        FakeHusky.__init__(self, **kw)
        self.snaps = 0

    def snap(self):
        self.snaps += 1
        return "p%d.jpg" % self.snaps


def _make_arm():
    pwm = FakePwm(32)
    logs = []
    arm = drive.Arm(pwm, logs.append, swings=2, step_ms=100, settle_ms=200, cooldown_ms=5000, confirm_n=2, max_per_boot=2)
    return arm, pwm, logs


def test_arm_pin_does_not_collide():
    lcd_pins = {2, 4, 15, 18, 19, 23, 32}  # 液晶(lcd.py): CS=15 DC=2 RST=4 SCK=18 MISO=19 MOSI=23 バックライト=32
    other = {drive.PIN_LEFT, drive.PIN_RIGHT, drive.PIN_TRIG, drive.PIN_ECHO, drive.PIN_REAR, 21, 22, 0}  # 21/22 = I2C, 0 = BOOT
    assert drive.PIN_ARM not in lcd_pins, "アームのピンが、液晶と重なっている(GPIO32 は、バックライト)"
    assert drive.PIN_ARM not in other, "アームのピンが、ほかのものと重なっている"
    assert drive.PIN_ARM not in (6, 7, 8, 9, 10, 11), "フラッシュ用のピンは使えない"


def test_arm_us_angles():
    assert drive.arm_us(0) == 500
    assert drive.arm_us(180) == 2400
    assert drive.arm_us(90) == 1450
    assert drive.arm_us(-10) == 500 and drive.arm_us(999) == 2400, "範囲の外は、端に止める"


def test_arm_released_at_start():
    arm, pwm, logs = _make_arm()
    assert pwm.duty == 0, "最初は、信号を出さない(力を抜く)"
    assert not arm.busy()


def test_arm_swings_with_photos_before_and_after():
    arm, pwm, logs = _make_arm()
    h = FakeSnapHusky(x=320)
    assert arm.update(h, 0, 30, True) is False, "1回目の近い測定では、まだ振らない(ノイズ対策)"
    assert arm.update(h, 100, 30, True) is True, "2回続けて近い → 振り始める"
    assert h.snaps == 1 and arm.before == "p1.jpg", "振る まえ に、1枚撮る"
    assert pwm.duty == drive.Drive._duty(drive.arm_us(arm.out_deg)), "振り出す角度へ"
    assert arm.update(h, 150, 30, True) is True and pwm.duty == drive.Drive._duty(drive.arm_us(arm.out_deg))
    arm.update(h, 200, 30, True)  # step_ms(100) たった → 戻る
    assert pwm.duty == drive.Drive._duty(drive.arm_us(arm.rest_deg))
    arm.update(h, 300, 30, True)  # もう1回、振り出す
    assert pwm.duty == drive.Drive._duty(drive.arm_us(arm.out_deg))
    arm.update(h, 400, 30, True)  # 戻る
    assert arm.update(h, 500, 30, True) is True and arm.state == "settle", "2回振り終わり → 止まるのを待つ"
    assert pwm.duty == 0, "待つ間は、力を抜く"
    assert h.snaps == 1
    assert arm.update(h, 600, 30, True) is True, "settle_ms(200) 前は、まだ撮らない"
    assert arm.update(h, 700, 30, True) is False and arm.state == "idle", "待ったあと、撮って、終わり"
    assert h.snaps == 2 and arm.after == "p2.jpg", "振った あと にも、1枚撮る"
    assert len(logs) == 1 and logs[0].endswith(",30,p1.jpg,p2.jpg"), logs


def test_arm_conditions_not_met():
    arm, pwm, logs = _make_arm()
    far = FakeSnapHusky(x=320)
    for t in range(0, 1000, 100):
        assert arm.update(far, t, 80, True) is False, "遠い(35cm より)と振らない"
        assert arm.update(far, t, None, True) is False, "距離が測れないときも、振らない"
    side = FakeSnapHusky(x=100)
    for t in range(2000, 3000, 100):
        assert arm.update(side, t, 30, True) is False, "鳥が中央にいないときは、振らない"
    none = FakeSnapHusky(faces=0)
    for t in range(4000, 5000, 100):
        assert arm.update(none, t, 30, True) is False, "鳥がいないとき(壁だけ)は、振らない"
    held = FakeSnapHusky(x=320, holding=True)
    for t in range(6000, 7000, 100):
        assert arm.update(held, t, 30, True) is False, "検出が途切れて枠を残しているだけのときは、振らない"
    off = FakeSnapHusky(x=320)
    for t in range(8000, 9000, 100):
        assert arm.update(off, t, 30, False) is False, "走行が切のときは、振らない"
    assert off.snaps == 0 and far.snaps == 0 and arm.count == 0


def test_arm_one_far_reading_resets_confirmation():
    arm, pwm, logs = _make_arm()
    h = FakeSnapHusky(x=320)
    assert arm.update(h, 0, 30, True) is False
    assert arm.update(h, 100, 80, True) is False, "途中で遠い値が出たら、数え直す"
    assert arm.update(h, 200, 30, True) is False, "近いのが、続けて 2 回、ではない"
    assert arm.update(h, 300, 30, True) is True


def _run_sequence(arm, h, t0):
    t = t0
    arm.update(h, t, 30, True)
    t += 10
    arm.update(h, t, 30, True)  # 振り始め
    while arm.busy():
        t += 100
        arm.update(h, t, 30, True)
    return t


def test_arm_cooldown_and_max_per_boot():
    arm, pwm, logs = _make_arm()
    h = FakeSnapHusky(x=320)
    t = _run_sequence(arm, h, 0)
    assert arm.count == 1
    for dt in range(0, 4000, 100):  # クールダウン(5 秒)の間は、振らない
        assert arm.update(h, t + dt, 30, True) is False
    assert arm.count == 1
    t = _run_sequence(arm, h, t + 5100)
    assert arm.count == 2, "5 秒あけたら、また振る"
    t = t + 6000
    for dt in range(0, 1000, 100):
        assert arm.update(h, t + dt, 30, True) is False, "上限(2 回)に達したら、もう振らない"
    assert arm.count == 2 and len(logs) == 2


def test_arm_default_has_no_count_limit():
    assert drive.ARM_MAX_PER_BOOT == 0, "標準は、回数の上限なし"
    pwm = FakePwm(32)
    arm = drive.Arm(pwm, None, swings=1, step_ms=100, settle_ms=100, cooldown_ms=1000, confirm_n=1)
    h = FakeSnapHusky(x=320)
    t = 0
    for i in range(50):  # 50 回振っても、止まらない(間隔だけで抑える)
        t += 1100
        arm.update(h, t, 30, True)
        while arm.busy():
            t += 100
            arm.update(h, t, 30, True)
    assert arm.count == 50


def test_arm_survives_photo_and_log_failure():
    class BadHusky(FakeSnapHusky):
        def snap(self):
            raise OSError("camera")
    pwm = FakePwm(32)

    def bad_log(line):
        raise OSError("flash full")
    arm = drive.Arm(pwm, bad_log, swings=1, step_ms=100, settle_ms=100, confirm_n=1)
    h = BadHusky(x=320)
    t = 0
    arm.update(h, t, 30, True)
    while arm.busy():
        t += 100
        arm.update(h, t, 30, True)
    assert arm.before == "" and arm.after == "", "写真が撮れなくても、アームは最後まで動いて、止まる"
    assert arm.state == "idle" and pwm.duty == 0


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("OK ", t.__name__)
    print("すべて成功 (%d 件)" % len(tests))
