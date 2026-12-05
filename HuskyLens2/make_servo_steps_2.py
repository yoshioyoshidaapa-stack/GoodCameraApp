# 中学生にも分かる、サーボ試験の配線の手順図を作るプログラム。 実行: python3 make_servo_steps.py
W,H=1400,1760
o=[]
def add(s): o.append(s)
def line(pts,col,w=6,dash=None,cap="round"):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="%s"%s/>'%(d,col,w,cap,(' stroke-dasharray="%s"'%dash) if dash else ""))
def text(x,y,s,size=20,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def rect(x,y,w,h,fill,stroke="#333",sw=2,r=8):
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%d"/>'%(x,y,w,h,r,fill,stroke,sw))
def circ(x,y,r,fill,stroke="#000",sw=2): add('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="%d"/>'%(x,y,r,fill,stroke,sw))
def panel(x,y,w,h,num,title,color):
    rect(x,y,w,h,"#ffffff",color,4,14)
    rect(x,y,w,52,color,color,2,14)
    text(x+18,y+36,"STEP %s　%s"%(num,title),26,"#fff",bold=True)
RED="#d11"; BLK="#222"; BRN="#7a4a1a"; ORG="#f08000"; GRN="#1a8a3c"; BLU="#1e5fe0"

text(700,48,"サーボ2個の試験　つなぎ方（中学生にもわかる版）",34,"#123","middle",True)
text(700,80,"かならず「電気を切った状態」で、ぜんぶ つないでから、最後に電気を入れます。",20,"#a00","middle",True)
text(700,108,"※ 設計図です。実機では まだ試していません。線の色は、この図の中だけの意味です。",16,"#666","middle")

# ---------------- STEP 1 ----------------
X,Y=30,130
panel(X,Y,660,400,1,"端子台アダプタに 線をつなぐ","#7a3fb0")
rect(X+340,Y+90,200,240,"#222","#000",2,10)            # black body
rect(X+540,Y+165,100,90,"#bbb","#666",2,4)              # USB plug
text(X+590,Y+205,"USB",20,"#333","middle",True); text(X+590,Y+232,"バッテリーへ",14,"#333","middle")
rect(X+250,Y+90,90,240,"#2e9e4a","#146a2a",2,6)         # green terminal
ys=[Y+140,Y+195,Y+250,Y+305]
for yy in ys:
    circ(X+295,yy,16,"#d9d9d9","#555",2); add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#555" stroke-width="3"/>'%(X+285,yy,X+305,yy))
text(X+356,ys[0]+7,"V+（プラス）",20,"#ff8a8a","start",True)
text(X+356,ys[1]+7,"D−（つながない）",16,"#aaa"); text(X+356,ys[2]+7,"D+（つながない）",16,"#aaa")
text(X+356,ys[3]+7,"−（マイナス）",20,"#ffffff","start",True)
line([(X+30,ys[0]),(X+280,ys[0])],RED,9)
line([(X+30,ys[3]),(X+280,ys[3])],BLK,9)
text(X+30,ys[0]-16,"赤い線",21,RED,bold=True); text(X+30,ys[3]-16,"黒い線",21,"#111",bold=True)
text(X+30,Y+362,"線の先を 5mm むいて、ねじで しっかり止める",20,"#111",bold=True)
text(X+30,Y+388,"（細い銅の線が、となりに さわらないように）",17,"#a00")

# ---------------- STEP 2 ----------------
X,Y=710,130
panel(X,Y,660,400,2,"ブレッドボードに さす","#c44")
cols=3; cw=58
bw=cols*cw+30
bx=X+250; by=Y+90
text(bx+bw//2,by-14,"縦に５つの穴は、中で つながっている",16,"#333","middle")
rect(bx,by,bw,190,"#f4b4b4","#a22",3,12)
def cxof(c): return bx+44+c*cw
for c in range(cols):
    for r in range(5):
        circ(cxof(c),by+72+r*22,5,"#5a1a1a","#2a0a0a",1)
cA=cxof(0); cB=cxof(1)
rect(cA-20,by+56,40,118,"#fff","#d11",3,10); rect(cB-20,by+56,40,118,"#fff","#222",3,10)
for r in range(5):
    circ(cA,by+72+r*22,5,"#d11","#600",1); circ(cB,by+72+r*22,5,"#555","#000",1)
text(cA,by+30,"Ａ",26,RED,"middle",True); text(cB,by+30,"Ｂ",26,"#111","middle",True)
text(cA,by+48,"＋5V",14,RED,"middle",True); text(cB,by+48,"GND",14,"#111","middle",True)
def stubL(row,col,label):
    yy=by+72+row*22
    line([(bx-40,yy),(cA,yy)],col,6); text(bx-46,yy+6,label,16,col,"end",True)
def stubR(row,col,label):
    yy=by+72+row*22
    line([(cB,yy),(bx+bw+40,yy)],col,6); text(bx+bw+46,yy+6,label,16,col,"start",True)
stubL(0,RED,"端子台の赤から"); stubL(1,RED,"左サーボの赤へ"); stubL(2,RED,"右サーボの赤へ")
stubR(0,BLK,"端子台の黒から"); stubR(1,BRN,"左サーボの茶へ"); stubR(2,BRN,"右サーボの茶へ"); stubR(3,BLK,"ESP32のGNDへ")
cy0=by+210
rect(cA-14,cy0,cB-cA+28,50,"#223","#000",2,12)
text((cA+cB)/2,cy0+30,"470µF",16,"#fff","middle",True)
line([(cA,by+174),(cA,cy0)],RED,4); line([(cB,by+174),(cB,cy0)],BLK,4)
text(cA-22,cy0+30,"＋の足（長い）",16,RED,"end",True); text(cB+36,cy0+30,"−の足（印のある側）",16,"#111","start",True)
text(X+330,Y+388,"コンデンサの向きは、まちがえない！（破裂することがある）",18,"#a00","middle",True)

# ---------------- STEP 3 ----------------
X,Y=30,560
panel(X,Y,660,400,3,"サーボ（2個）に 線をつなぐ","#d6a010")
rect(X+30,Y+80,200,100,"#3a7bd5","#123a7a",3,10)           # servo body
rect(X+230,Y+100,40,60,"#ddd","#666",2,4)                     # shaft
text(X+130,Y+125,"サーボ ×2",26,"#fff","middle",True); text(X+130,Y+152,"左（2個目）と 右（1個目）",15,"#fff","middle")
px=[X+60,X+90,X+120]
cols3=[BRN,RED,ORG]
for p,c in zip(px,cols3): line([(p,Y+180),(p,Y+226)],c,7)
rect(X+40,Y+226,100,34,"#222","#000",2,6); text(X+90,Y+249,"コネクタ",14,"#fff","middle")
lv={BRN:Y+372,RED:Y+346,ORG:Y+320}
for p,c in zip(px,cols3):
    line([(p,Y+260),(p,lv[c]),(X+330,lv[c])],c,6)
text(X+340,lv[ORG]+7,"橙（信号）→ 左は D27 ／ 右は D26",19,ORG,bold=True)
text(X+340,lv[RED]+7,"赤（＋）→ ブレッドボードの Ａ",20,RED,bold=True)
text(X+340,lv[BRN]+7,"茶（−）→ ブレッドボードの Ｂ",20,BRN,bold=True)
text(X+300,Y+100,"2個とも 同じつなぎ方",20,"#111",bold=True)
text(X+300,Y+130,"車輪を付けて OK（机に ふれない）",19,"#a00",bold=True)
text(X+300,Y+170,"色を まちがえない！",22,"#a00",bold=True)
text(X+300,Y+200,"茶 ＝ マイナス",20,BRN,bold=True); text(X+300,Y+226,"赤 ＝ プラス",20,RED,bold=True); text(X+300,Y+252,"橙 ＝ 信号（しんごう）",20,ORG,bold=True)
text(X+300,Y+285,"左サーボ＝2個目 ／ 右サーボ＝1個目",18,"#a00",bold=True)

# ---------------- STEP 4 ----------------
X,Y=710,560
panel(X,Y,660,400,4,"ESP32 に つなぐ","#1a8a8a")
pins=["EN","VP","VN","D34","D35","D32","D25","D33","D26","D27","D14","D12","D13","GND","VIN"]
px0=X+30; pw=41
text(X+330,Y+80,"ESP32 の 上側の ピン（針）の列",19,"#333","middle",True)
rect(X+16,Y+160,628,50,"#1c1c1c","#000",2,6)
for i,p in enumerate(pins):
    cx=px0+i*pw+14
    col="#ccc"
    if p=="D26": col="#f08000"
    if p=="D27": col="#1a8a8a"
    if p=="GND": col="#ffffff"
    circ(cx,Y+185,9,col,"#999",2)
    lc={"D26":ORG,"D27":"#1a8a8a","GND":"#111","VIN":"#d11"}.get(p,"#666")
    bold=' font-weight="bold"' if p in ("D27","D26","GND","VIN") else ""
    add('<text x="%d" y="%d" font-size="16" fill="%s" text-anchor="start"%s transform="rotate(-90 %d %d)">%s</text>'%(cx+5,Y+152,lc,bold,cx+5,Y+152,p))
i26=pins.index("D26"); i25=pins.index("D27"); iG=pins.index("GND"); iV=pins.index("VIN")
cx26=px0+i26*pw+14; cx25=px0+i25*pw+14; cxG=px0+iG*pw+14; cxV=px0+iV*pw+14
line([(cx25,Y+198),(cx25,Y+250),(X+60,Y+250)],"#1a8a8a",8); text(X+60,Y+242,"左サーボの橙 → D27",18,"#1a8a8a",bold=True)
line([(cx26,Y+198),(cx26,Y+280),(X+60,Y+280)],ORG,8); text(X+60,Y+272,"右サーボの橙 → D26",18,ORG,bold=True)
line([(cxG,Y+198),(cxG,Y+316),(X+60,Y+316)],BLK,8); text(X+60,Y+308,"黒（ブレッドボードの Ｂ へ）",18,"#111",bold=True)
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#d11" stroke-width="6"/><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#d11" stroke-width="6"/>'%(cxV-12,Y+168,cxV+12,Y+202,cxV+12,Y+168,cxV-12,Y+202))
text(cxV+14,Y+232,"さわらない",16,"#d11","end",True)
text(X+330,Y+350,"つなぐのは「穴（メス）」の ジャンパー線（オス-メス）",19,"#111","middle",True)
text(X+330,Y+380,"下の列の 3V3 に 赤い線が さしてあったら、抜く",19,"#a00","middle",True)

# ---------------- STEP 5 : overview + order ----------------
X,Y=30,990
panel(X,Y,1340,350,5,"全体の つながり（かんたん図）","#2a6ad0")
def nbox(x,y,w,h,fill,stroke,t1,t2=None):
    rect(x,y,w,h,fill,stroke,3,12); text(x+w/2,y+38,t1,22,"#123","middle",True)
    if t2: text(x+w/2,y+66,t2,16,"#444","middle")
nbox(60,Y+90,230,100,"#fff4d6","#a60","バッテリー","USBの口①")
nbox(350,Y+90,240,100,"#f3e9ff","#639","端子台アダプタ","V+ と −")
nbox(650,Y+80,260,120,"#ffe3e3","#c44","ブレッドボード","A＝＋5V　B＝GND")
nbox(980,Y+80,300,120,"#fff0f0","#a33","サーボ ×2（左・右）","電気（赤・茶）と信号（橙）")
nbox(650,Y+250,260,80,"#eef3ff","#355","ESP32","D27（左）D26（右）と GND")
nbox(980,Y+250,300,80,"#eee","#666","パソコン","USBで電気とプログラム")
line([(290,Y+140),(350,Y+140)],RED,8); line([(590,Y+140),(650,Y+140)],RED,8)
line([(910,Y+140),(980,Y+140)],RED,8)
line([(780,Y+200),(780,Y+250)],BLK,8)
line([(910,Y+290),(980,Y+290)],"#7a3fb0",8)
line([(1130,Y+200),(1130,Y+225),(940,Y+225),(940,Y+290),(910,Y+290)],"none",1)
text(60,Y+250,"電気を入れる順番",21,"#a00",bold=True)
text(60,Y+282,"① ESP32 の USB を パソコンに つなぐ",19,"#111")
text(60,Y+310,"② バッテリーに 端子台アダプタを さす",19,"#111")
text(60,Y+338,"（外すときは ②→① の順）",17,"#a00")

# ---------------- 最終チェック ----------------
X,Y=30,1370
panel(X,Y,1340,350,6,"電気を入れる前の 最終チェック（ぜんぶ ✔ できたらOK）","#c0392b")
chk=["赤い線は ＋5V（A）、黒い線は GND（B）に つながっている（逆じゃない）",
     "コンデンサの向きは 合っている（長い足が ＋、印のある側が −）",
     "ESP32 の GND が ブレッドボードの B に つながっている",
     "左サーボの 橙 が D27、右サーボの 橙 が D26。 茶は どちらも B、赤は どちらも A",
     "線の先の細い銅線が、となりの穴や端子に さわっていない",
     "ESP32 の 3V3 に さしてある赤い線を 抜いた",
     "サーボ2個は テープで 固定。 車輪は 机に さわらず 浮いている"]
for i,c in enumerate(chk):
    rect(X+30,Y+82+i*34-18,22,22,"#fff","#333",2,3)
    text(X+66,Y+82+i*34,c,20,"#111")
text(X+30,Y+336,"困ったら すぐ バッテリーを外す。ブーンと うなるだけで 回らない時も、すぐ外す。",19,"#a00",bold=True)

svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, WenQuanYi Zen Hei, Hiragino Sans, Yu Gothic, sans-serif"><rect width="%d" height="%d" fill="#fafafa"/>%s</svg>'%(W,H,W,H,W,H,"\n".join(o))
open("docs/servo_test_steps_2servo.svg","w",encoding="utf-8").write(svg)
