# 距離センサー US-015 の、ブレッドボードでの配線図を作るプログラム。 実行: python3 make_sonar_diagram.py
W,H=1680,900
o=[]
def add(s): o.append(s)
def line(pts,col,w=6,dash=None):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"%s/>'%(d,col,w,(' stroke-dasharray="%s"'%dash) if dash else ""))
def text(x,y,s,size=20,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def rect(x,y,w,h,fill,stroke="#333",sw=2,r=8):
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%d"/>'%(x,y,w,h,r,fill,stroke,sw))
def circ(x,y,r,fill,stroke="#000",sw=2): add('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="%d"/>'%(x,y,r,fill,stroke,sw))
RED="#d11"; BLK="#222"; ORG="#f08000"; TEAL="#1a8a8a"; GRN="#7a9a20"

text(840,40,"距離センサー US-015 の つなぎ方（ブレッドボードの上）",30,"#123","middle",True)
text(840,68,"設計図です。実機では まだ試していません。かならず 電気を切った状態で つなぎます。",17,"#a00","middle",True)

# ---- 上: センサー ----
rect(330,92,380,86,"#2e9e4a","#146a2a",3,8)
circ(430,135,36,"#ccc","#666",3); circ(430,135,22,"#888","#444",2)
circ(610,135,36,"#ccc","#666",3); circ(610,135,22,"#888","#444",2)
text(520,128,"US-015",20,"#fff","middle",True); text(520,152,"（超音波センサー）",13,"#fff","middle")
# ピン(左から VCC, Trig, Echo, GND)
cols=[("VCC",380,RED),("Trig",450,ORG),("Echo",520,TEAL),("GND",590,BLK)]
for name,x,c in cols:
    add('<rect x="%d" y="178" width="8" height="40" fill="#bbb" stroke="#555"/>'%(x-4))
    text(x+8,206,name,15,c,"start",True)
# ---- ブレッドボード ----
rect(300,225,420,180,"#f4b4b4","#a22",3,12)
text(510,247,"ブレッドボード（赤い板。縦に5つの穴は 中で つながっている）",14,"#a22","middle")
CX=[380,450,520,590,660]
names=["C1","C2","C3","C4","C5"]
for i,x in enumerate(CX):
    rect(x-22,255,44,136,"#fff","#c66" if i!=4 else "#1a8a8a",2,8)
    for r in range(5): circ(x,275+r*28,5,"#5a1a1a","#2a0a0a",1)
text(735,300,"C5 ＝ 分かれ目",15,TEAL,"start",True)
for x,n in zip(CX[:4],("VCC","Trig","Echo","GND")): pass
# ピンが差さっている最上段の穴
for x in CX[:4]: circ(x,275,7,"#fff","#111",2)
# 抵抗 R1: C3(Echo) <-> C5 (行3)   R2: C5 <-> C4 (行4)
y3=275+2*28; y4=275+3*28
line([(520,y3),(545,y3)],"#666",3); line([(635,y3),(660,y3)],"#666",3)
rect(545,y3-9,90,18,"#e6c36a","#7a5a10",2,5); text(590,y3-14,"1kΩ（R1）",14,"#7a5a10","middle",True)
for bx,bc in ((552,"#8a4b2a"),(566,"#111"),(580,"#111"),(594,"#8a4b2a"),(618,"#8a4b2a")):
    add('<rect x="%d" y="%d" width="7" height="18" fill="%s"/>'%(bx,y3-9,bc))
line([(590,y4),(604,y4)],"#666",3); line([(646,y4),(660,y4)],"#666",3)
rect(604,y4-9,42,18,"#e6c36a","#7a5a10",2,5); text(735,y4+4,"R2 = 2kΩ （C5 と C4 のあいだ）",14,"#7a5a10","start",True)
for bx,bc in ((609,"#d11"),(619,"#111"),(629,"#111"),(639,"#8a4b2a")):
    add('<rect x="%d" y="%d" width="5" height="18" fill="%s"/>'%(bx,y4-9,bc))

# ---- 電源の短い線(ほかの線との交差をさけるため、印だけ) ----
line([(380,391),(380,430)],RED,7); text(380,452,"＋5V",20,RED,"middle",True); text(380,474,"（グループAへ）",15,RED,"middle")
line([(590,391),(590,430)],BLK,7); text(590,452,"GND",20,"#111","middle",True); text(590,474,"（グループBへ）",15,"#111","middle")

# ---- 下: ESP32 のピンの列 ----
pins=["EN","VP","VN","D34","D35","D32","D25","D33","D26","D27","D14","D12","D13","GND","VIN"]
X0=150; PW=65; PY=640
rect(X0-35,PY,PW*15,56,"#1c1c1c","#000",2,6)
text(X0-35,PY-95,"ESP32 の 上側の ピン（針）の列",18,"#333",bold=True)
for i,p in enumerate(pins):
    x=X0+i*PW
    col={"D25":TEAL,"D14":ORG}.get(p,"#ccc")
    circ(x,PY+28,10,col,"#999",2)
    lc={"D25":TEAL,"D14":ORG,"D12":"#d11","VIN":"#d11"}.get(p,"#666")
    bold=' font-weight="bold"' if p in ("D25","D14","D12","VIN") else ""
    add('<text x="%d" y="%d" font-size="17" fill="%s" text-anchor="start"%s transform="rotate(90 %d %d)">%s</text>'%(x-5,PY+66,lc,bold,x-5,PY+66,p))
xD33=X0+6*PW; xD14=X0+10*PW
# Trig(C2,x=450) -> D14 : 下に伸ばして、右へ、下へ
line([(450,y3+0),(450,y3)],ORG,1)
line([(450,391),(450,520),(xD14,520),(xD14,PY+20)],ORG,7)
# Echo分かれ目(C5,x=660) -> D33
line([(660,391),(660,590),(xD33,590),(xD33,PY+20)],TEAL,7)
# 交差の印: Trig の横線(y=520) が C5 の縦線(x=660)と交わる所を、途切れさせる
add('<rect x="650" y="511" width="20" height="18" fill="#ffffff"/>')
line([(660,505),(660,535)],TEAL,7)
add('<path d="M 640 520 L 649 520" stroke="#f08000" stroke-width="7"/><path d="M 671 520 L 680 520" stroke="#f08000" stroke-width="7"/>')
text(xD14+16,566,"Trig → D14",18,ORG,bold=True)
text(xD33-24,566,"分かれ目 → D25（文字）",18,TEAL,"end",True)
text(X0-35+PW*15-10,PY+170,"D12 と VIN には、何もつながない",15,"#d11","end",True)

# ---- 右側: 手順・注意 ----
rect(1180,92,480,330,"#fff","#789",2,10)
text(1200,124,"つなぎ方のまとめ",22,"#123",bold=True)
rows=[("VCC",RED,"グループA（＋5V）へ"),("GND","#111","グループB（GND）へ"),("Trig",ORG,"ESP32 の D14 へ（オス-メス線）"),("Echo",TEAL,"1kΩ → 分かれ目 → ESP32「D25」ピンへ")]
for i,(n,c,t) in enumerate(rows):
    y=160+i*40
    rect(1200,y-22,70,30,c,"#000",1,6); text(1235,y-1,n,18,"#fff","middle",True); text(1282,y-1,t,17,"#111")
text(1200,330,"分かれ目（C5）→ 2kΩ（R2）→ GND の列（C4）",17,"#111")
text(1200,360,"5V の Echo を、2本の抵抗で 約3.3V に下げて、",16,"#a00"); text(1200,382,"ESP32 に 渡します（ESP32 は 3.3V まで）",16,"#a00")
rect(1180,440,480,150,"#fff8e0","#a80",2,10)
text(1200,470,"抵抗の見分け方（色の帯）",20,"#540",bold=True)
text(1200,502,"1kΩ ＝ 茶・黒・黒・茶・茶（台紙に「1K」）",17,"#111")
text(1200,532,"2kΩ ＝ 赤・黒・黒・茶・茶（台紙に「2K」）",17,"#111")
text(1200,562,"取り違えないこと！ （逆だと、距離が読めない）",17,"#a00",bold=True)
rect(1180,605,480,200,"#eef8ee","#3a8",2,10)
text(1200,635,"電気を入れる順番",20,"#134",bold=True)
text(1200,667,"① 写真を撮って、配線を見直す",17,"#111")
text(1200,697,"② ESP32 の USB を パソコンに つなぐ",17,"#111")
text(1200,727,"③ バッテリーに 端子台アダプタを さす",17,"#111")
text(1200,757,"④ sonar_test.py を動かして、手を近づける",17,"#111")
text(1200,787,"（外すときは ③ → ② の順）",15,"#a00")

svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, WenQuanYi Zen Hei, Hiragino Sans, Yu Gothic, sans-serif"><rect width="%d" height="%d" fill="#fafafa"/>%s</svg>'%(W,H,W,H,W,H,"\n".join(o))
open("docs/sonar_wiring.svg","w",encoding="utf-8").write(svg)
