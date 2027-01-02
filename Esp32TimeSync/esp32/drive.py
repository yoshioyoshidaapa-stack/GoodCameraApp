# クローラーの走行: 鳥が中央なら前進、右寄りなら右に回る、左寄りなら左に回る、見えなければ止まる。
# サーボ(連続回転タイプ)を2個、左右のキャタピラに使う想定。
#
# ★ 最初に、ここの数字を、実物に合わせて直す(servo_test.py で確かめる) ★
PIN_LEFT = 27  # 左のサーボの信号線をつなぐ GPIO 番号(D27。 D25 は印字が読みにくいので、D27 に変えた)
PIN_RIGHT = 26  # 右のサーボの信号線をつなぐ GPIO 番号
STOP_US = 1500  # 止まる信号の長さ(マイクロ秒)。サーボによって、少しずれる(1450〜1550)
STOP_US_LEFT = 1500  # 左(D27)。 調整ネジで、止まる位置を 1500 に合わせた(2個とも、1500 で止まることを動画で確認)
STOP_US_RIGHT = 1500  # 右(D26)。 同上
SPEED_US = 100  # 回る速さ。大きいほど速い(最大 500 くらい)。最初は小さく
# 動画で測った実測(サーボ1個・無負荷): 止まる 1440 から -100 で 65 rpm、+100 で 57 rpm、+120 で 約 65 rpm。
# 短い側と長い側で、同じ速さにするため、別々の差を使う。(信号が 止まる長さより長い側 = PLUS、短い側 = MINUS)
SPEED_PLUS_US = 120
SPEED_MINUS_US = 100
# サーボごとの補正(動画で測った実測)。 (長い側の差, 短い側の差)。 約 65 rpm になるようにそろえてある。
#   右(GPIO26)= 1個目のサーボ: 長い側 +120 → 約65 rpm / 短い側 -100 → 約65 rpm
#   左(GPIO27)= 2個目のサーボ: 長い側 約+112 → 約65 rpm / 短い側 約-116 → 約65 rpm (2個目の -100: 60 rpm、-150: 76 rpm からの計算)
# 2個同時の動画(servo_speed_both.py)の測定から、約65 rpm になる差を計算(直線補間)。 止まる長さ(上の STOP_US_*)からの差。
SPEEDS_RIGHT = (96, 185)  # 右(D26): 長い側 +96 / 短い側 -185。 servo_test の動画(止まる位置 1500): D26 の短い側は、-185 でも 53〜56 rpm 止まりだったので、全体の目標を 65 → 55 rpm に下げて、長い側を 127 → 96 に
SPEEDS_LEFT = (60, 165)  # 左(D27): 長い側 +60 / 短い側 -165。 動画(test6): D27 の forward が 62.7 rpm と D26 の 54.7 より速かったので、長い側を 73 → 60 に(予想: forward 約 58.8、right 約 56.6)
INVERT_LEFT = False  # 左のサーボが逆に回るなら True(履歴: 最初 False → 車体に載せて逆だったので True → サーボを付け直したあと、まだ逆(画面 FWD で後ろに下がる)だったので、False に戻した)
INVERT_RIGHT = True  # 右のサーボは、向きが左右反対につくので、ふつう左と逆(履歴: 最初 True → False → 今回 True に戻した)
# 判定(カメラの画面は横 640 ピクセル。中央は 320)
IMG_W = 640
CENTER_BAND = 100  # 中央から、左右にこの幅(ピクセル)の中なら「中央」(220〜420)
NEAR_W = 320  # 鳥の枠の幅がこれ以上なら、近いので止まる
# 偵察(鳥が画面にいないとき、探して回る)。時間はミリ秒。実物に合わせて直す。
LOST_MS = 3000  # 鳥を見失ってから、この時間は、止まって待つ(すぐ探しに行かない)
TURN_MS = 170  # 探すとき、1回に回る時間(500 で約 90 度回った(利用者の観察)ので、約 30 度 = 約 170。 turn_test.py で、実際の角度を測って直す)
TRACK_TURN_MS = 120  # (150 でも、まだ大きいと言われたので 120 に) (メインの繰り返しが 0.1〜0.25 秒かかるので、指示の長さを、ぴったり測って止める(main.py)。 動画(スロー240)で、約 210ms 回って約 28 度、500ms で約 90 度 → 約 15 度ねらいで 150) # (85 は回らず、120 は回りすぎ(急)だったので、中間の 100。 実機で見て直す) 鳥が中央からずれているとき、1回に回る時間(85 だと、サーボが動き出す前に終わって、回らなかったので 120 に。 実機で見て直す)。 回ったあと止まって、カメラの結果を待つ
TRACK_LOOK_MS = 1100  # (カメラの結果は 1 秒に 1 回しか更新されない(poll_ms=1000)ので、それより長く止まって、新しい結果を待つ。 500 だと、古い結果で、続けて回ってしまう) 鳥を追って回ったあと、止まって見る時間(短く回る→止まって見る、をくり返す。 回りすぎ・急すぎを防ぐ)
LOOK_MS = 1200  # 回ったあと、止まって見る時間(動いている間は、画像がぶれて、見つかりにくい)
STEPS_PER_TURN = 12  # 「回る→見る」を、この回数やったら(だいたい1周)、少し前進する
FORWARD_MS = 2000  # 1周しても見つからないとき、前進する時間
# 前方の壁よけ(超音波距離センサー HC-SR04 など)
PIN_TRIG = 14  # センサーの TRIG をつなぐ GPIO 番号(D14)
PIN_REAR = 13  # 後ろ向きにつける赤外線の障害物センサー(KY-032 など)の OUT をつなぐ GPIO 番号。物があると 0(LOW)になる
PIN_ECHO = 33  # センサーの ECHO をつなぐ GPIO 番号(★5V の ECHO は、抵抗2本で 3.3V 以下に下げてから)
STOP_CM = 5  # これより近いものが前にあれば、前進をやめる(センチ)(利用者の希望で 25 → 5。 センサーの測れる下限は約 2cm。 止まるまでの惰性で、ぶつかるかもしれない)
CONFIRM_N = 2  # 近いという測定が、続けて何回出たら、本当に近いと判断するか(ノイズ対策)
BACK_MS = 1000  # ぶつかりそうなとき、後ろに下がる時間
AVOID_TURN_MS = 1000  # 下がったあと、壁から離れる向きに、最低これだけ回る時間
CLEAR_CM = 60  # 前がこれより遠くなるまで、回り続ける(角に追い込まれても、抜け出せるように)
AVOID_TURN_MAX_MS = 4000  # 回り続ける時間の上限(出口が見つからなくても、止まらず次へ進む)

# --- 威嚇アーム(角度が決められる SG90 を 1 個) ---
PIN_ARM = 25  # アームのサーボの信号線をつなぐ GPIO 番号(基板の文字は D33 ← この基板は D33 と D25 の文字が入れ替わっている)。★GPIO32 は、液晶のバックライトなので、使えない。arm_test.py で、テスターで確かめる
ARM_REST_DEG = 20  # アームを引っ込めておく角度(度)。 0 や 180 のぎりぎりは、サーボが唸るので、少し内側
ARM_OUT_DEG = 110  # アームを振り出す角度(度)
ARM_SWINGS = 3  # 1回の威嚇で、振る回数(行って戻るで 1 回)
ARM_STEP_MS = 400  # 行く(または戻る)のに、待つ時間
ARM_SETTLE_MS = 800  # 振り終わって、止まるまで待ってから「あと」の写真を撮る時間
ARM_CM = 35  # 鳥が中央にいて、これより近いと、威嚇する(センチ)。 止まる距離(STOP_CM)より、遠くにする
ARM_CONFIRM_N = 2  # 近いという測定が、続けて何回出たら、振るか
ARM_COOLDOWN_MS = 60000  # 1回振ったあと、次に振るまで、あける時間(鳥を怖がらせすぎない・電池と写真の節約)
ARM_MAX_PER_BOOT = 0  # 電源を入れてから、振る回数の上限。 0 = 上限なし(間隔 ARM_COOLDOWN_MS だけで抑える)
ARM_LOG = "arm_log.txt"  # 威嚇のたびに、1行ずつ、書き足す記録(あと・まえ の写真の名前など)
ARM_LOG_MAX_BYTES = 20000  # 記録ファイルが、これより大きくなったら、書くのをやめる(基板の保存場所を、使い切らないため。振る動作は続ける)

try:
    from time import ticks_diff
except ImportError:  # パソコンの Python で試験するとき
    def ticks_diff(a, b):
        return a - b


def decide(x, w=0, img_w=IMG_W, band=CENTER_BAND, near_w=NEAR_W):
    """鳥の位置 x (枠の中心) と幅 w から、動きを決める: 'forward' / 'left' / 'right' / 'stop'。"""
    if x is None:
        return "stop"
    if w >= near_w:
        return "stop"  # 近づいた
    c = img_w // 2
    if x < c - band:
        return "left"
    if x > c + band:
        return "right"
    return "forward"


def wheel_signs(cmd):
    """動き -> (左, 右)。1 = 前に回す / -1 = 後ろに回す / 0 = 止める。(その場で回る: 左右を逆に回す)"""
    if cmd == "forward":
        return (1, 1)
    if cmd == "back":
        return (-1, -1)
    if cmd == "left":
        return (-1, 1)  # 左に回る = 左を後ろ、右を前
    if cmd == "right":
        return (1, -1)
    return (0, 0)


def pulse_us(sign, invert, speed=SPEED_US, stop=STOP_US, speed_minus=None):
    """回す向きと、サーボの向きの反転から、信号の長さ(マイクロ秒)を決める。0 は「信号を出さない」=止まる。
    speed = 止まる長さより長い信号にするときの差。 speed_minus = 短い信号にするときの差(なければ speed と同じ)。"""
    if sign == 0:
        return 0
    if invert:
        sign = -sign
    if sign > 0:
        return stop + speed
    return stop - (speed if speed_minus is None else speed_minus)


class Drive:
    def __init__(self, pwm_factory, pin_left=PIN_LEFT, pin_right=PIN_RIGHT,
                 invert_left=INVERT_LEFT, invert_right=INVERT_RIGHT, speed=SPEED_US, stop=STOP_US,
                 stop_left=None, stop_right=None, speed_minus=None, speeds_left=None, speeds_right=None):
        self.left = pwm_factory(pin_left)
        self.right = pwm_factory(pin_right)
        self.invert_left = invert_left
        self.invert_right = invert_right
        self.speed = speed
        self.speed_minus = speed_minus
        # (長い側の差, 短い側の差)。 なければ、左右とも speed / speed_minus を使う
        self.speeds_left = speeds_left if speeds_left is not None else (speed, speed if speed_minus is None else speed_minus)
        self.speeds_right = speeds_right if speeds_right is not None else (speed, speed if speed_minus is None else speed_minus)
        self.stop_us = stop
        self.stop_left = stop if stop_left is None else stop_left  # 左右で、止まる長さが違ってもよい
        self.stop_right = stop if stop_right is None else stop_right
        self.enabled = False  # 電源を入れた直後は、動かさない(BOOT ボタンで入れる)
        self.cmd = "stop"
        self._apply("stop")

    @staticmethod
    def _duty(us):
        return int(us * 65535 // 20000)  # 周期 20ms(50Hz)に対する、信号の長さ

    def _apply(self, cmd):
        sl, sr = wheel_signs(cmd)
        self.left.duty_u16(self._duty(pulse_us(sl, self.invert_left, self.speeds_left[0], self.stop_left, self.speeds_left[1])))
        self.right.duty_u16(self._duty(pulse_us(sr, self.invert_right, self.speeds_right[0], self.stop_right, self.speeds_right[1])))
        self.cmd = cmd

    def command(self, cmd):
        """動きを指示する。入り切りが「切」なら、いつでも止める。"""
        if not self.enabled:
            cmd = "stop"
        if cmd != self.cmd:
            self._apply(cmd)

    def stop(self):
        self._apply("stop")

    def toggle(self):
        self.enabled = not self.enabled
        if not self.enabled:
            self.stop()
        return self.enabled


def _track(husky, current):
    """鳥が見えているときの動き。検出が一瞬途切れて枠を残している間(holding)は、今の動きを続ける。"""
    if husky.holding:
        return current
    first = husky.first
    if husky.faces <= 0 or first is None:
        return None  # 鳥はいない
    return decide(first["x"], first["w"])


class Sonar:
    """超音波距離センサー。measure() で、前にあるものまでの距離(センチ)を返す。何も返ってこなければ None。"""

    def __init__(self, trig, echo, pulse_fn, sleep_us, timeout_us=15000):
        self.trig = trig
        self.echo = echo
        self.pulse_fn = pulse_fn  # machine.time_pulse_us
        self.sleep_us = sleep_us
        self.timeout_us = timeout_us  # 15 ms = 約2.5 m まで

    def measure(self):
        self.trig.value(0)
        self.sleep_us(2)
        self.trig.value(1)
        self.sleep_us(10)
        self.trig.value(0)
        t = self.pulse_fn(self.echo, 1, self.timeout_us)
        if t is None or t <= 0:
            return None
        return t / 58.0  # 音が往復する時間 → 距離(cm)


class Planner:
    """見えているときは追いかけ、見えなくなったら、しばらく待ってから、回って探す(偵察)。"""

    def __init__(self, lost_ms=LOST_MS, turn_ms=TURN_MS, look_ms=LOOK_MS, steps=STEPS_PER_TURN,
                 forward_ms=FORWARD_MS, img_w=IMG_W, stop_cm=STOP_CM, confirm_n=CONFIRM_N,
                 back_ms=BACK_MS, avoid_turn_ms=AVOID_TURN_MS, clear_cm=CLEAR_CM,
                 avoid_turn_max_ms=AVOID_TURN_MAX_MS, track_turn_ms=TRACK_TURN_MS, track_look_ms=TRACK_LOOK_MS):
        self.lost_ms = lost_ms
        self.track_turn_ms = track_turn_ms
        self.track_look_ms = track_look_ms
        self.turn_ms = turn_ms
        self.look_ms = look_ms
        self.steps = steps
        self.forward_ms = forward_ms
        self.img_w = img_w
        self.stop_cm = stop_cm
        self.confirm_n = confirm_n
        self.back_ms = back_ms
        self.avoid_turn_ms = avoid_turn_ms
        self.clear_cm = clear_cm
        self.avoid_turn_max_ms = avoid_turn_max_ms
        self.reset(0)

    def reset(self, now):
        self.last_seen = now  # 見失った(または、探し始めた)時刻
        self.side = 1  # 探すときに回る向き: 1 = 右 / -1 = 左(最後に鳥が見えた側を向く)
        self.scouting = False
        self.phase = "turn"
        self.phase_start = now
        self.step_n = 0
        self._raw = "stop"  # 鳥を追うとき、判定そのもの(少しずつ回す前の動き)
        self._tphase = None  # 鳥を追って回るとき: 'pause' = 回したあと止まって見ている / None = 回っていない
        self.pulse_ms = 0  # 0 でなければ、今回の動きを、この長さ(ミリ秒)だけやって、止める(main.py が、ぴったり測る)
        self._tstart = now
        self.avoiding = False  # 壁をよけている最中
        self.avoid_phase = "back"
        self.avoid_start = now
        self._near_n = 0
        self.blocked = False  # 前に、近いものがある

    def _update_blocked(self, dist_cm):
        if dist_cm is not None and dist_cm < self.stop_cm:
            self._near_n += 1
        else:
            self._near_n = 0  # 測れなかった(遠い)ときも、近くないとみなす
        self.blocked = self._near_n >= self.confirm_n

    def _turn_cmd(self):
        return "right" if self.side > 0 else "left"

    def update(self, husky, now, current, dist_cm=None, rear=False):
        """いまの動き ('forward' / 'back' / 'left' / 'right' / 'stop') を返す。
        dist_cm: 前方の距離センサーの値(センチ)。なし(None)なら、壁よけはしない。
        rear: 後ろの赤外線センサーが、物を見つけたら True。下がっている最中なら、すぐ下がるのをやめる。"""
        self._update_blocked(dist_cm)
        if husky is None or not husky.is_ready():
            self.reset(now)  # つながっていない間は止まる。つながったら、待ってから探し始める
            return "stop"
        if self.avoiding:  # 壁をよけている最中は、これを最後までやる: 下がる → 離れる向きに回る
            elapsed = ticks_diff(now, self.avoid_start)
            if self.avoid_phase == "back":
                if elapsed < self.back_ms and not rear:
                    return "back"
                self.avoid_phase = "turn"
                self.avoid_start = now
                return self._turn_cmd()
            if elapsed < self.avoid_turn_ms:
                return self._turn_cmd()
            if elapsed < self.avoid_turn_max_ms and dist_cm is not None and dist_cm < self.clear_cm:
                return self._turn_cmd()  # まだ前が近い: 空いている方向を向くまで、回り続ける
            self.avoiding = False  # よけ終わり: 探すのを、見る(止まる)ところから再開
            self.phase = "look"
            self.phase_start = now
            self.step_n = 0
            return "stop"
        cmd = _track(husky, self._raw)
        self._raw = cmd if cmd is not None else "stop"
        if cmd in ("left", "right"):  # 鳥が中央からずれている: 急に回らず、短く回す → 止まって見る、をくり返す
            if self._tphase is None or ticks_diff(now, self._tstart) >= self.track_look_ms:
                self._tphase = "pause"  # 回し始めた時刻から数える(回す時間は短いので、止まって見る時間とみなす)
                self._tstart = now
                self.pulse_ms = self.track_turn_ms
                cmd_out = cmd
            else:
                cmd_out = "stop"
        else:
            self._tphase = None
            cmd_out = cmd
        if cmd is not None:  # 鳥が見えている
            self.last_seen = now
            self.scouting = False
            first = husky.first
            if first is not None:
                self.side = 1 if first["x"] >= self.img_w // 2 else -1
            if cmd == "forward" and self.blocked:
                return "stop"  # 鳥は前にいるが、手前に壁などがある: ぶつからないよう止まる
            return cmd_out
        if ticks_diff(now, self.last_seen) < self.lost_ms:
            return "stop"  # 見失った直後は、止まって待つ
        if not self.scouting:
            self.scouting = True
            self.phase = "turn"
            self.phase_start = now
            self.step_n = 0
        elapsed = ticks_diff(now, self.phase_start)
        if self.phase == "turn":
            if elapsed >= self.turn_ms:
                self.phase = "look"
                self.phase_start = now
                return "stop"
            return "right" if self.side > 0 else "left"
        if self.phase == "look":
            if elapsed >= self.look_ms:
                self.step_n += 1
                self.phase_start = now
                if self.step_n >= self.steps:
                    self.phase = "forward"
                    self.step_n = 0
                    return "forward"
                self.phase = "turn"
                return "right" if self.side > 0 else "left"
            return "stop"
        if self.blocked:  # 前進中に、前が近い: 下がって、壁から離れる向きに回る(毎回、向きを替えて、角にはまらないように)
            self.avoiding = True
            self.avoid_phase = "back"
            self.avoid_start = now
            self.side = -self.side
            return "back"
        if elapsed >= self.forward_ms:  # forward
            self.phase = "turn"
            self.phase_start = now
            return "right" if self.side > 0 else "left"
        return "forward"


def arm_us(deg):
    """角度(度)→ サーボに送る信号の長さ(マイクロ秒)。 SG90 は、だいたい 500〜2400 µs で 0〜180 度。"""
    deg = 0 if deg < 0 else (180 if deg > 180 else deg)
    return int(500 + deg * 1900 // 180)


class Arm:
    """鳥に最接近したときに、アームを振って威嚇する。振る「まえ」と「あと」に、写真を撮る(効果を見るため)。
    鳥に当てないよう、短く軽いアームで、振り出す角度も小さめにしておくこと。
    update() が True の間は、アームの動作中なので、車輪は止める。"""

    def __init__(self, pwm, log_fn=None, rest_deg=ARM_REST_DEG, out_deg=ARM_OUT_DEG, swings=ARM_SWINGS,
                 step_ms=ARM_STEP_MS, settle_ms=ARM_SETTLE_MS, near_cm=ARM_CM, confirm_n=ARM_CONFIRM_N,
                 cooldown_ms=ARM_COOLDOWN_MS, max_per_boot=ARM_MAX_PER_BOOT,
                 img_w=IMG_W, band=CENTER_BAND):
        self.pwm = pwm
        self.log_fn = log_fn
        self.rest_deg = rest_deg
        self.out_deg = out_deg
        self.swings = swings
        self.step_ms = step_ms
        self.settle_ms = settle_ms
        self.near_cm = near_cm
        self.confirm_n = confirm_n
        self.cooldown_ms = cooldown_ms
        self.max_per_boot = max_per_boot
        self.img_w = img_w
        self.band = band
        self.count = 0  # 電源を入れてから、振った回数
        self.state = "idle"  # idle(待ち) / swing(振っている) / settle(止まるのを待つ)
        self._near_n = 0
        self._last_end = None  # 前回、振り終わった時刻
        self._start = 0
        self._phase_start = 0
        self._n = 0  # 何回目の振りか
        self._out = False  # 今、振り出す向きか
        self.dist = None
        self.before = ""
        self.after = ""
        self.release()

    def _go(self, deg):
        self.pwm.duty_u16(Drive._duty(arm_us(deg)))

    def release(self):
        """信号を止める(サーボが力を抜く。唸り・電気の無駄づかいを防ぐ)。"""
        self.pwm.duty_u16(0)

    def busy(self):
        return self.state != "idle"

    def _bird_in_front(self, husky):
        if husky is None or not husky.is_ready() or husky.holding or husky.faces <= 0:
            return False
        first = husky.first
        if first is None:
            return False
        c = self.img_w // 2
        return c - self.band <= first["x"] <= c + self.band

    def _can_trigger(self, now):
        if self.max_per_boot > 0 and self.count >= self.max_per_boot:
            return False
        if self._last_end is not None and ticks_diff(now, self._last_end) < self.cooldown_ms:
            return False
        return True

    def update(self, husky, now, dist_cm, enabled=True):
        """アームを進める。 動作中(車輪を止めるべきとき)は True を返す。
        enabled: 走行が「入」のときだけ、新しく振り始める(机の上で、勝手に振らないように)。"""
        if self.state == "idle":
            near = dist_cm is not None and dist_cm <= self.near_cm
            if near and enabled and self._bird_in_front(husky):
                self._near_n += 1
            else:
                self._near_n = 0
            if self._near_n >= self.confirm_n and self._can_trigger(now):
                self._near_n = 0
                self.count += 1
                self.dist = dist_cm
                self.before = self._snap(husky)  # 振る「まえ」の写真(撮っている間は、車輪を止める)
                self._start = now
                self.state = "swing"
                self._n = 0
                self._out = True
                self._phase_start = now
                self._go(self.out_deg)
                return True
            return False
        if self.state == "swing":
            if ticks_diff(now, self._phase_start) >= self.step_ms:
                self._phase_start = now
                if self._out:
                    self._out = False
                    self._go(self.rest_deg)
                else:
                    self._n += 1
                    if self._n >= self.swings:
                        self.state = "settle"
                        self.release()
                        return True
                    self._out = True
                    self._go(self.out_deg)
            return True
        # settle: 振り終わり。少し待ってから「あと」の写真
        if ticks_diff(now, self._phase_start) >= self.settle_ms:
            self.after = self._snap(husky)
            self._last_end = now
            self.state = "idle"
            self._write_log(now)
            return False
        return True

    def _snap(self, husky):
        try:
            return husky.snap() if husky is not None else ""
        except Exception:
            return ""

    def _write_log(self, now):
        if self.log_fn is None:
            return
        try:
            self.log_fn("%d,%s,%s,%s" % (now, "-" if self.dist is None else "%d" % int(self.dist),
                                         self.before or "-", self.after or "-"))
        except Exception:
            pass
