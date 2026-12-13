W,H=1200,800
o=[]
def add(s): o.append(s)
def line(pts,col,w=5):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>'%(d,col,w))
def text(x,y,s,size=15,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def dot(x,y,c="#111"): add('<circle cx="%d" cy="%d" r="6" fill="%s"/>'%(x,y,c))
def pin(x,y,c): add('<circle cx="%d" cy="%d" r="8" fill="%s" stroke="#000" stroke-width="2"/>'%(x,y,c))
RED="#d11"; BLK="#222"; ORG="#f08000"; TEAL="#1a8a8a"
# wires
line([(250,200),(760,200)],RED)                       # VCC -> VIN
line([(250,280),(660,280),(660,340),(760,340)],ORG)   # Trig -> D14
line([(250,360),(300,360)],TEAL); line([(380,360),(520,360),(520,420),(760,420)],TEAL)  # Echo -> 1k -> node -> D33
line([(520,420),(520,450)],TEAL); line([(520,490),(520,520)],BLK)
# black: GND pin -> bus -> up at x=720 (gaps at y340,y420) -> ESP GND
line([(250,440),(300,440),(300,520),(720,520),(720,433)],BLK)
line([(720,407),(720,353)],BLK)
line([(720,327),(720,260),(760,260)],BLK)
dot(520,420,TEAL); dot(520,520,BLK)
# resistors
add('<rect x="300" y="348" width="80" height="24" fill="#fff" stroke="#111" stroke-width="3"/>'); text(340,340,"1kΩ",16,"#111","middle",True)
add('<rect x="508" y="450" width="24" height="40" fill="#fff" stroke="#111" stroke-width="3"/>'); text(492,476,"2kΩ",16,"#111","end",True)
text(535,412,"分かれ目",14,"#066","start",True)
# US-015
add('<rect x="40" y="150" width="210" height="330" rx="12" fill="#e6f3e6" stroke="#363" stroke-width="3"/>')
text(145,182,"US-015",22,"#131","middle",True); text(145,204,"（距離センサー）",13,"#363","middle")
for y,c,l in ((200,RED,"VCC"),(280,ORG,"Trig"),(360,TEAL,"Echo"),(440,BLK,"GND")):
    pin(250,y,c); text(235,y+5,l,17,"#111","end",True)
text(145,500,"＊足の並びは、基板の表の印字で確認",12,"#363","middle")
# ESP32
add('<rect x="760" y="150" width="400" height="330" rx="12" fill="#eef3ff" stroke="#355" stroke-width="3"/>')
text(960,182,"ESP32 基板（左側のピン）",20,"#123","middle",True)
for y,c,l,sub in ((200,RED,"VIN","USB から来る 5V"),(260,BLK,"GND",""),(340,ORG,"D14",""),(420,TEAL,"D25","基板の文字。中身は GPIO33")):
    pin(760,y,c); text(780,y+6,l,18,"#111","start",True)
    if sub: text(840,y+6,sub,13,"#a00")
text(780,300,"・・・（D13、D12 は、とばす）",12,"#567"); text(780,380,"・・・（D27、D26、D33 は、とばす）",12,"#567")
text(960,462,"USB ケーブル → パソコン（COM5）",14,"#730","middle",True)
# title
text(600,40,"US-015 だけを試す 最低限の回路図",28,"#123","middle",True)
text(600,66,"サーボも、バッテリーも、いりません。電気は、パソコンの USB から、ESP32 の VIN 経由で取ります。設計図で、実機では未確認。",13,"#a00","middle")
# notes
add('<rect x="40" y="560" width="1120" height="215" rx="10" fill="#fffbe0" stroke="#a80" stroke-width="2"/>')
text(60,590,"つなぎ方（US-015 の 4 本の足 ＋ 抵抗 2 本）",17,"#540",bold=True)
lines=["① VCC（赤）→ ESP32 の VIN      ② GND（黒）→ ESP32 の GND      ③ Trig（橙）→ D14（直接）",
"④ Echo（青緑）→ 1kΩ → 「分かれ目」 → 「D25」と書いてあるピン      ⑤ 「分かれ目」 → 2kΩ → GND の線",
"・ 先に、テスターで、VIN と GND の間が 約 5V あるか 確かめる（ESP32 を USB につないだ状態）。",
"・ 1kΩ と 2kΩ を、取り違えない。Echo を、ESP32 に直接つながない（5V が出て、壊れるおそれ）。",
"・ 黒い線が、橙や青緑の線と交差する所は、つながっていません（線が、途切れている所）。",
"・ 手順： 配線 → 写真を撮って確認 → ESP32 を USB につなぐ → sonar_test.py を実行。"]
for i,l in enumerate(lines): text(60,620+i*24,l,15,"#111" if not l.startswith("・ 1k") else "#a00")
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, WenQuanYi Zen Hei, Hiragino Sans, Yu Gothic, sans-serif"><rect width="%d" height="%d" fill="#ffffff"/>%s</svg>'%(W,H,W,H,W,H,"\n".join(o))
open("/home/user/GoodCameraApp/HuskyLens2/docs/sonar_minimal.svg","w",encoding="utf-8").write(svg)
