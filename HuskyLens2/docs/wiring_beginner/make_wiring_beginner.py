# 初めての人向けの配線図（後ろの赤外線センサーなし）を HTML で作る。
# 1ページに1つの部品だけを描き、線が交差しないように置いている。
# 使い方: python3 make_wiring_beginner.py  → wiring_beginner.html ができる（PDF化は Playwright で）
import os

RED, BLACK, ORANGE, GREEN, BLUE, BROWN, PURPLE, GRAY = (
    "#d62020", "#222", "#f08000", "#1f9e3a", "#1f5fd6", "#8b4513", "#7a3fb0", "#bbb")
FONT = 'font-family="IPAPGothic, IPAGothic, sans-serif"'

# ESP32 のピン列（USB の口に近い方から）
PINS = ["VIN", "GND", "D13", "D12", "D14", "D27", "D26", "D33",
        "D25", "D32", "D35", "D34", "VN", "VP", "EN"]
EX, EY, EW, EH = 520, 120, 560, 215     # 基板の位置と大きさ
PX0, PSTEP = 540, 36                     # ピンの x 座標
PIN_X = {n: PX0 + i * PSTEP for i, n in enumerate(PINS)}
PIN_Y = EY + EH                          # ピン列の y（基板の下の辺）
PLUS_Y, GND_Y = 55, 585                  # ＋5V の列（上）と GND の列（下）


def t(x, y, s, size=14, color="#222", anchor="middle", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}" {FONT}>{s}</text>')


def wire(pts, color, w=5):
    d = " ".join(f"{x},{y}" for x, y in pts)
    return (f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def num(x, y, n, color="#222"):
    return (f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{color}" stroke-width="2.5"/>'
            + t(x, y + 5, n, 14, color, weight="bold"))


def dot(x, y, color="#222"):
    return f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>'


def esp32(used, show_pins=True, ex=EX, ey=EY):
    s = [f'<rect x="{ex}" y="{ey}" width="{EW}" height="{EH}" rx="10" fill="#1d3557" stroke="#0d1b2a" stroke-width="2"/>',
         f'<rect x="{ex-22}" y="{ey+80}" width="30" height="50" rx="5" fill="#c0c0c0" stroke="#666"/>',
         t(ex - 7, ey + 150, "USB", 11, "#333"),
         f'<rect x="{ex+150}" y="{ey+35}" width="260" height="120" rx="4" fill="#89b4d8" stroke="#ddd"/>',
         t(ex + 280, ey + 90, "ESP32 基板", 20, "#fff", weight="bold"),
         t(ex + 280, ey + 115, "（液晶つき）", 13, "#fff"),
         t(ex + 280, ey + 180, "BOOT ボタンなど", 11, "#aac")]
    if show_pins:
        py = ey + EH
        for n in PINS:
            x = PX0 + (ex - EX) + PINS.index(n) * PSTEP
            if n in used:
                s.append(f'<circle cx="{x}" cy="{py}" r="9" fill="{used[n]}" stroke="#fff" stroke-width="2"/>')
            else:
                s.append(f'<circle cx="{x}" cy="{py}" r="6" fill="#777"/>')
            s.append(t(x, py - 16, n, 11 if n not in used else 12,
                       "#fff" if n in used else "#9ab", weight="bold" if n in used else "normal"))
    return "".join(s)


def bars(note=True):
    s = [f'<rect x="20" y="{PLUS_Y-9}" width="1180" height="18" rx="9" fill="{RED}"/>',
         t(30, PLUS_Y - 15, "＋5V の列（赤い線の仲間）… ブレッドボードの ＋5V 列", 13, RED, "start", "bold"),
         f'<rect x="20" y="{GND_Y-9}" width="1180" height="18" rx="9" fill="{BLACK}"/>',
         t(30, GND_Y + 30, "GND の列（黒い線の仲間）… ブレッドボードの GND 列", 13, BLACK, "start", "bold")]
    return "".join(s)


def servo(x, y, name, pin, signal_side):
    # 箱は x..x+180, y..y+80。信号(橙)は上、赤(＋)も上、茶(−)は下
    s = [f'<rect x="{x}" y="{y}" width="180" height="80" rx="8" fill="#e8e8f0" stroke="#555" stroke-width="2"/>',
         f'<circle cx="{x+130}" cy="{y+40}" r="22" fill="#fff" stroke="#555"/>',
         f'<rect x="{x+126}" y="{y+18}" width="8" height="44" fill="#aaa"/>',
         t(x + 60, y + 36, name, 15, weight="bold"),
         t(x + 60, y + 58, "SG90-HV", 12, "#555")]
    return "".join(s)


def page(title, sub, svg, rows, note=""):
    tr = "".join(
        f'<tr><td class="n">{r[0]}</td><td><span class="sw" style="background:{r[1]}"></span>{r[2]}</td>'
        f'<td>{r[3]}</td><td>{r[4]}</td><td class="ck">□</td></tr>' for r in rows)
    return f'''<section class="page"><h1>{title}</h1><p class="sub">{sub}</p>
<svg viewBox="0 0 1220 640" width="100%">{svg}</svg>
<table><tr><th>番号</th><th>線の色</th><th>どこから</th><th>どこへ</th><th>済</th></tr>{tr}</table>
<p class="note">{note}</p></section>'''


pages = []

# ---------------- 1. 電源 ----------------
s = [bars()]
# バッテリー
s.append('<rect x="50" y="150" width="190" height="260" rx="14" fill="#f3e9ff" stroke="#7a3fb0" stroke-width="3"/>')
s.append(t(145, 185, "モバイル", 17, weight="bold") + t(145, 207, "バッテリー", 17, weight="bold"))
for i, (yy, lab) in enumerate([(250, "口③"), (310, "口①"), (370, "口②")]):
    s.append(f'<rect x="222" y="{yy-12}" width="22" height="24" fill="#bbb" stroke="#555"/>')
    s.append(t(200, yy + 5, lab, 14, PURPLE, "end", "bold"))
# 端子台
s.append('<rect x="60" y="440" width="170" height="75" rx="8" fill="#fff3d6" stroke="#c08000" stroke-width="2"/>')
s.append(t(145, 470, "USB 端子台", 15, weight="bold") + t(145, 492, "（ネジで線を止める）", 11, "#555"))
s.append(t(95, 508, "＋", 13, RED, weight="bold") + t(195, 508, "−", 13, BLACK, weight="bold"))
# HuskyLens2 電源ボード
s.append('<rect x="1092" y="130" width="96" height="80" rx="8" fill="#e6f4ea" stroke="#2a8a2a" stroke-width="2"/>')
s.append(t(1140, 160, "HuskyLens2", 12, weight="bold") + t(1140, 180, "電源ボード", 12))
s.append(esp32({"GND": BLACK}))
# USB ケーブル
s.append(wire([(244, 250), (470, 250), (470, 100), (1140, 100), (1140, 130)], PURPLE, 7) + num(700, 100, "③", PURPLE))
s.append(wire([(244, 310), (498, 310), (498, 225)], PURPLE, 7) + num(380, 310, "①", PURPLE))
s.append(wire([(244, 370), (270, 370), (270, 425), (145, 425), (145, 440)], PURPLE, 7) + num(285, 398, "②", PURPLE))
# 端子台 → 列
s.append(wire([(95, 515), (95, 530), (35, 530), (35, PLUS_Y)], RED) + dot(35, PLUS_Y, RED) + num(35, 300, "1", RED))
s.append(wire([(195, 515), (195, GND_Y)], BLACK) + dot(195, GND_Y) + num(195, 550, "2"))
# ESP32 GND → GND 列
gx = PIN_X["GND"]
s.append(wire([(gx, PIN_Y), (gx, GND_Y)], BLACK, 6) + dot(gx, GND_Y) + num(gx, 470, "3"))
s.append(t(gx + 22, 440, "← いちばん大事な線", 14, "#c00", "start", "bold"))
s.append(t(gx + 22, 460, "（これが無いと、ESP32 がセンサーの信号を読めない）", 12, "#c00", "start"))
# コンデンサ
cx = 1205
s.append(wire([(cx, PLUS_Y), (cx, 420)], RED, 4) + wire([(cx, 460), (cx, GND_Y)], BLACK, 4))
s.append(f'<rect x="{cx-14}" y="420" width="28" height="40" rx="6" fill="#2a3f7a"/>' + t(cx, 446, "C", 14, "#fff", weight="bold"))
s.append(dot(cx, PLUS_Y, RED) + dot(cx, GND_Y))
s.append(t(cx - 25, 420, "コンデンサ 1000µF", 13, anchor="end", weight="bold") + t(cx - 25, 440, "足の長い方(＋) → 上(赤)", 13, RED, "end")
         + t(cx - 25, 460, "短い方(−) → 下(黒)", 13, BLACK, "end"))
pages.append(page(
    "その1　電気の通り道（電源）",
    "バッテリーの3つの口から、それぞれ USB ケーブルで電気を配る。端子台の電気は「＋5V の列」と「GND の列」に出す。",
    "".join(s),
    [("①", PURPLE, "USB ケーブル", "バッテリーの 口①", "ESP32 基板の USB"),
     ("②", PURPLE, "USB ケーブル", "バッテリーの 口②", "USB 端子台"),
     ("③", PURPLE, "USB ケーブル", "バッテリーの 口③", "HuskyLens2 の電源ボード"),
     ("1", RED, "赤", "端子台の ＋", "ブレッドボードの ＋5V 列"),
     ("2", BLACK, "黒", "端子台の −", "ブレッドボードの GND 列"),
     ("3", BLACK, "黒", "ESP32 の GND ピン", "ブレッドボードの GND 列　★必ず"),
     ("C", "#2a3f7a", "コンデンサ", "長い足(＋)", "＋5V 列（短い足は GND 列）")],
    "⚠ コンデンサは向きを逆にすると、ふくらんだり破裂したりすることがあります。本体の帯（−の印）がある側が GND 列です。"))

# ---------------- 2. サーボ ----------------
s = [bars(), esp32({"D27": ORANGE, "D26": ORANGE})]
lx, ly, rx, ry = 270, 420, 930, 420
s.append(servo(lx, ly, "左サーボ", "D27", "left") + servo(rx, ry, "右サーボ", "D26", "right"))
# 左: 信号 D27
p27 = PIN_X["D27"]
s.append(wire([(p27, PIN_Y), (p27, 380), (420, 380), (420, ly)], ORANGE) + num(560, 380, "4", ORANGE))
s.append(wire([(300, ly), (300, PLUS_Y)], RED) + dot(300, PLUS_Y, RED) + num(300, 250, "5", RED))
s.append(wire([(360, ly + 80), (360, GND_Y)], BROWN) + dot(360, GND_Y) + num(360, 545, "6", BROWN))
# 右: 信号 D26
p26 = PIN_X["D26"]
s.append(wire([(p26, PIN_Y), (p26, 380), (960, 380), (960, ry)], ORANGE) + num(870, 380, "7", ORANGE))
s.append(wire([(1150, ry), (1150, PLUS_Y)], RED) + dot(1150, PLUS_Y, RED) + num(1150, 250, "8", RED))
s.append(wire([(1050, ry + 80), (1050, GND_Y)], BROWN) + dot(1050, GND_Y) + num(1050, 545, "9", BROWN))
s.append(t(610, 470, "サーボの線は3本：", 13, anchor="middle", weight="bold")
         + t(610, 492, "橙 ＝ 信号（命令）", 13, ORANGE) + t(610, 512, "赤 ＝ ＋（電気）", 13, RED)
         + t(610, 532, "茶 ＝ −（GND）", 13, BROWN))
pages.append(page(
    "その2　車輪のサーボ（左右2つ）",
    "電気（赤・茶）は列からもらい、命令（橙）だけを ESP32 のピンから送る。左は D27、右は D26。",
    "".join(s),
    [("4", ORANGE, "橙（信号）", "左サーボ", "ESP32 の D27"),
     ("5", RED, "赤（＋）", "左サーボ", "＋5V 列"),
     ("6", BROWN, "茶（−）", "左サーボ", "GND 列"),
     ("7", ORANGE, "橙（信号）", "右サーボ", "ESP32 の D26"),
     ("8", RED, "赤（＋）", "右サーボ", "＋5V 列"),
     ("9", BROWN, "茶（−）", "右サーボ", "GND 列")],
    "サーボの線の色は製品によって違うことがあります。左右を逆につなぐと、鳥と反対へ曲がります（D27＝左、D26＝右）。"))

# ---------------- 3. 距離センサー ----------------
s = [bars(), esp32({"D14": ORANGE, "D33": BLUE})]
bx, by = 360, 455
s.append(f'<rect x="{bx}" y="{by}" width="300" height="80" rx="8" fill="#2a9d4a" stroke="#14532d" stroke-width="2"/>')
s.append(f'<circle cx="{bx+70}" cy="{by+42}" r="27" fill="#ddd" stroke="#555"/><circle cx="{bx+230}" cy="{by+42}" r="27" fill="#ddd" stroke="#555"/>')
s.append(t(bx + 150, by + 40, "US-015", 16, "#fff", weight="bold") + t(bx + 150, by + 62, "距離センサー", 12, "#fff"))
vx, tx, ex_, gx2 = bx + 40, bx + 110, bx + 180, bx + 260
for x, lab in [(vx, "VCC"), (tx, "Trig"), (ex_, "Echo"), (gx2, "GND")]:
    s.append(f'<rect x="{x-4}" y="{by-14}" width="8" height="14" fill="#aaa"/>' + t(x, by + 16, lab, 11, "#fff"))
top = by - 14
# VCC(茶) → ＋5V
s.append(wire([(vx, top), (vx, 420), (330, 420), (330, PLUS_Y)], BROWN) + dot(330, PLUS_Y, RED) + num(330, 250, "10", BROWN))
# Trig(橙) → D14
p14, p33 = PIN_X["D14"], PIN_X["D33"]
s.append(wire([(tx, top), (tx, 375), (p14, 375), (p14, PIN_Y)], ORANGE) + num(560, 375, "11", ORANGE))
# Echo(緑) → 1kΩ → 分かれ目
jy, jx = 405, 760
s.append(wire([(ex_, top), (ex_, jy), (600, jy)], GREEN) + num(565, jy, "12", GREEN))
s.append(f'<rect x="600" y="{jy-11}" width="80" height="22" rx="4" fill="#f6e7c8" stroke="#555"/>' + t(640, jy - 18, "1kΩ", 13, weight="bold"))
s.append(wire([(680, jy), (jx, jy)], GREEN))
# 分かれ目 → D33（青）
s.append(wire([(jx, jy), (p33, jy), (p33, PIN_Y)], BLUE) + num(p33 + 28, 372, "13", BLUE))
s.append(dot(jx, jy, "#c00") + t(jx, jy + 28, "分かれ目", 13, "#c00", weight="bold"))
# 分かれ目 → 2kΩ → GND
s.append(wire([(jx, jy), (jx, 440)], BLACK, 4))
s.append(f'<rect x="{jx-11}" y="440" width="22" height="70" rx="4" fill="#f6e7c8" stroke="#555"/>' + t(jx + 18, 480, "2kΩ", 13, anchor="start", weight="bold"))
s.append(wire([(jx, 510), (jx, GND_Y)], BLACK, 4) + dot(jx, GND_Y) + num(jx + 30, 550, "14"))
# GND(黒) → GND 列
s.append(wire([(gx2, top), (gx2, 430), (700, 430), (700, GND_Y)], BLACK) + dot(700, GND_Y) + num(700, 515, "15"))
s.append('<rect x="860" y="410" width="330" height="115" rx="8" fill="#fff0ee" stroke="#d9534f" stroke-width="2"/>'
         + t(1025, 436, "⚠ Echo は 5V が出る", 14, "#c00", weight="bold")
         + t(1025, 460, "ESP32 は 3.3V まで。", 13)
         + t(1025, 482, "Echo 側に 1kΩ、GND 側に 2kΩ。", 13)
         + t(1025, 504, "逆にすると、距離が読めない。", 13))
pages.append(page(
    "その3　前の距離センサー US-015",
    "Trig は「測れ」の合図（ESP32 → センサー）、Echo は返事（センサー → ESP32）。Echo だけ、抵抗2本で電圧を下げてから D33 へ。",
    "".join(s),
    [("10", BROWN, "茶（VCC）", "センサーの VCC", "＋5V 列　※サーボの茶（GND）と意味がちがう"),
     ("11", ORANGE, "橙（Trig）", "センサーの Trig", "ESP32 の D14"),
     ("12", GREEN, "緑（Echo）", "センサーの Echo", "1kΩ の片方の足"),
     ("13", BLUE, "青", "分かれ目（1kΩ のもう片方）", "ESP32 の D33"),
     ("14", "#f6e7c8", "2kΩ 抵抗", "分かれ目", "GND 列"),
     ("15", BLACK, "黒（GND）", "センサーの GND", "GND 列")],
    "抵抗の色：1kΩ＝茶・黒・黒・茶・茶、2kΩ＝赤・黒・黒・茶・茶（5本帯。前の図に書いてあったもの）。迷ったらテスターで測る。抵抗の2本の足は、ブレッドボードの別々の列に差す。"))

# ---------------- 4. カメラ ----------------
s = []
ey4 = 250
s.append(f'<rect x="{EX}" y="{ey4}" width="{EW}" height="{EH}" rx="10" fill="#1d3557" stroke="#0d1b2a" stroke-width="2"/>')
s.append(f'<rect x="{EX+150}" y="{ey4+45}" width="260" height="120" rx="4" fill="#89b4d8" stroke="#ddd"/>')
s.append(t(EX + 280, ey4 + 100, "ESP32 基板", 20, "#fff", weight="bold"))
s.append(f'<rect x="{EX-22}" y="{ey4+80}" width="30" height="50" rx="5" fill="#c0c0c0" stroke="#666"/>')
pins4 = [("D21", 760, GREEN), ("D22", 840, BLUE), ("GND", 920, BLACK)]
for n, x, c in pins4:
    s.append(f'<circle cx="{x}" cy="{ey4}" r="9" fill="{c}" stroke="#fff" stroke-width="2"/>' + t(x, ey4 + 28, n, 13, "#fff", weight="bold"))
s.append(t(EX + 280, ey4 + 195, "↑ USB の列とは反対側の列にあるピン（並び順は基板の文字で確かめる）", 12, "#cde"))
# HuskyLens2
s.append('<rect x="1010" y="40" width="190" height="150" rx="10" fill="#333"/>'
         '<circle cx="1105" cy="100" r="34" fill="#4a90d9" stroke="#ccc" stroke-width="4"/>'
         + t(1105, 168, "HuskyLens2", 15, "#fff", weight="bold"))
s.append(wire([(760, ey4), (760, 70), (1010, 70)], GREEN) + num(880, 70, "16", GREEN))
s.append(wire([(840, ey4), (840, 110), (1010, 110)], BLUE) + num(925, 110, "17", BLUE))
s.append(wire([(920, ey4), (920, 150), (1010, 150)], BLACK) + num(965, 150, "18"))
# 赤はつながない
s.append(wire([(1105, 190), (1105, 240), (1060, 240)], RED) + t(1045, 246, "✕", 22, "#c00", "end", "bold"))
s.append('<rect x="980" y="270" width="225" height="110" rx="8" fill="#fff0ee" stroke="#d9534f" stroke-width="2"/>'
         + t(1092, 296, "赤い線（＋）は つながない", 14, "#c00", weight="bold")
         + t(1092, 320, "カメラは 口③ から別に", 13) + t(1092, 340, "電気をもらっているので、", 13)
         + t(1092, 362, "先をテープで巻いておく", 13, "#c00"))
# 電源ボード
s.append('<rect x="60" y="430" width="230" height="80" rx="8" fill="#e6f4ea" stroke="#2a8a2a" stroke-width="2"/>'
         + t(175, 463, "HuskyLens2 電源ボード", 14, weight="bold") + t(175, 487, "（その1 で 口③ とつないだ）", 12, "#555"))
s.append(t(40, 80, "I2C の線は3本：", 15, anchor="start", weight="bold")
         + t(40, 108, "緑 SDA ＝ データ（中身）", 14, GREEN, "start")
         + t(40, 132, "青 SCL ＝ タイミングの合図", 14, BLUE, "start")
         + t(40, 156, "黒 GND ＝ 0V の基準をそろえる", 14, BLACK, "start"))
pages.append(page(
    "その4　カメラ HuskyLens2",
    "カメラとは 3本の線（緑・青・黒）で話をする（I2C）。電気は 口③ から別にもらうので、赤い線は ESP32 につながない。",
    "".join(s),
    [("16", GREEN, "緑（SDA）", "HuskyLens2", "ESP32 の D21"),
     ("17", BLUE, "青（SCL）", "HuskyLens2", "ESP32 の D22"),
     ("18", BLACK, "黒（GND）", "HuskyLens2", "ESP32 の GND"),
     ("✕", RED, "赤（＋）", "HuskyLens2", "どこにもつながない（先をテープで巻く）")],
    "※ HuskyLens2 の線の色は、今つないでいるケーブルの色（引き継ぎメモより）。"))

# ---------------- 5. まとめ ----------------
summary = '''<section class="page"><h1>その5　電気を入れる前の チェック</h1>
<div class="cols"><div>
<h2>図の見方</h2>
<ul>
<li>丸い数字（①〜③、1〜18）は、線の番号。各ページの表と同じ番号。</li>
<li>線の色は、図の中での色（実物の線の色は表の「線の色」を見る）。</li>
<li>上の赤い帯＝「＋5V の仲間」、下の黒い帯＝「GND の仲間」。帯に・（点）がある所で、つながっている。</li>
<li>点が無い所で線が重なって見えても、つながっていない（この図では重ならないように描いた）。</li>
<li>後ろの赤外線センサー（KY-032）は、今回はつながない。D13 は空いたままで OK。</li>
</ul>
<h2>同じ「茶色」でも意味がちがう</h2>
<table class="small"><tr><th>部品</th><th>茶色の線の意味</th></tr>
<tr><td>サーボ</td><td>−（GND）→ GND 列</td></tr>
<tr><td>距離センサー US-015</td><td>＋（VCC）→ ＋5V 列</td></tr></table>
<h2>つなぐ順番</h2>
<ol>
<li>バッテリーの USB を<b>全部抜いた状態</b>で、その1 → その4 の順につなぐ。</li>
<li>1ページ終わるごとに、表の「済」に印をつける。</li>
<li>真上から、明るい所で、ピントを合わせて写真を撮る。</li>
</ol>
</div><div>
<h2>電気を入れる前の 5つの確認</h2>
<table class="small">
<tr><th>確認すること</th><th>済</th></tr>
<tr><td>＋5V 列と GND 列が、直接つながっていない（ショートしていない）</td><td class="ck">□</td></tr>
<tr><td>ESP32 の GND と、GND 列が、黒い線（3番）でつながっている</td><td class="ck">□</td></tr>
<tr><td>コンデンサの長い足が ＋5V 列、帯のある側が GND 列</td><td class="ck">□</td></tr>
<tr><td>距離センサーの Echo は 1kΩ を通っている（D33 に直接つながっていない）</td><td class="ck">□</td></tr>
<tr><td>HuskyLens2 の赤い線は、どこにもつながっていない</td><td class="ck">□</td></tr>
</table>
<h2>電気を入れたら</h2>
<ul>
<li>熱い・こげくさい・煙 → すぐにバッテリーの USB を抜く。</li>
<li>テスター（直流 20V）で、＋5V 列と GND 列のあいだが 5V 前後か測る。</li>
<li>距離センサーだけを試すときは <code>sonar_test.py</code>。</li>
</ul>
<h2>使うピンの まとめ</h2>
<table class="small"><tr><th>ESP32 のピン</th><th>つなぐもの</th></tr>
<tr><td>D27</td><td>左サーボの信号（橙）</td></tr><tr><td>D26</td><td>右サーボの信号（橙）</td></tr>
<tr><td>D14</td><td>距離センサーの Trig（橙）</td></tr><tr><td>D33</td><td>距離センサーの分かれ目（Echo を 1kΩ で下げたもの）</td></tr>
<tr><td>D21 / D22</td><td>HuskyLens2 の SDA（緑）/ SCL（青）</td></tr><tr><td>GND</td><td>GND 列（3番）と HuskyLens2 の黒（18番）</td></tr></table>
</div></div>
<p class="note">これは設計図です。実機で全体を動かす確認は、まだしていません。ブレッドボードのどの穴に差すかは、今の差し方のままで大丈夫です（この図は「どれとどれをつなぐか」を表しています）。</p>
</section>'''
pages.append(summary)

html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>配線図（初めての人向け）</title>
<style>
@page {{ size: A4 landscape; margin: 9mm 11mm; }}
body {{ font-family: "IPAPGothic","IPAGothic",sans-serif; margin:0; color:#222; }}
.page {{ page-break-after: always; height: 190mm; overflow: hidden; }}
.page:last-child {{ page-break-after: auto; }}
h1 {{ font-size: 17pt; margin: 0 0 2px; color:#fff; background:#1f6f8b; padding:4px 12px; border-radius:6px; }}
h2 {{ font-size: 12pt; color:#1f6f8b; margin: 8px 0 3px; border-left:5px solid #1f6f8b; padding-left:6px; }}
.sub {{ font-size: 10.5pt; margin: 3px 0 0; }}
svg {{ display:block; height: 112mm; }}
table {{ border-collapse: collapse; width: 100%; font-size: 10pt; }}
th, td {{ border:1px solid #999; padding: 2px 6px; }}
th {{ background:#dbeef4; }}
td.n {{ text-align:center; font-weight:bold; width: 9mm; }}
td.ck {{ text-align:center; width: 9mm; font-size: 13pt; }}
.sw {{ display:inline-block; width: 22px; height: 10px; border-radius:3px; margin-right:6px; vertical-align: middle; border:1px solid #555; }}
.note {{ font-size: 9.5pt; color:#a00; margin: 4px 0 0; }}
.cols {{ display:flex; gap: 10mm; }} .cols > div {{ flex:1; }}
ul, ol {{ margin: 2px 0 4px; padding-left: 20px; font-size: 10.5pt; line-height: 1.6; }}
table.small {{ font-size: 10pt; margin-bottom: 4px; }}
</style></head><body>{"".join(pages)}</body></html>'''

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wiring_beginner.html")
open(out, "w", encoding="utf-8").write(html)
print(out)
