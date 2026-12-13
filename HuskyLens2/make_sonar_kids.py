W,H=1200,990
o=[]
def add(s): o.append(s)
def line(pts,col,w=8):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>'%(d,col,w))
def text(x,y,s,size=18,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def dot(x,y,c="#111",r=8): add('<circle cx="%d" cy="%d" r="%d" fill="%s"/>'%(x,y,r,c))
def pin(x,y,c): add('<circle cx="%d" cy="%d" r="11" fill="%s" stroke="#000" stroke-width="3"/>'%(x,y,c))
def num(x,y,n,c="#c00"):
    add('<circle cx="%d" cy="%d" r="17" fill="#fff" stroke="%s" stroke-width="4"/>'%(x,y,c)); text(x,y+7,n,20,c,"middle",True)
BR="#8a5a2b"; BLK="#222"; ORG="#f08000"; GRN="#1aa83c"; BLU="#1e5fe0"
def resistor(x,y,w,h,bands,vertical=False):
    # 本体
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="#f3dfb5" stroke="#6b4a1a" stroke-width="3"/>'%(x,y,w,h))
    n=len(bands)
    for i,c in enumerate(bands):
        if vertical:
            by=y+12+i*(h-24)/(n-1+0.0001)*0.92
            add('<rect x="%d" y="%d" width="%d" height="9" fill="%s"/>'%(x,by,w,c))
        else:
            bx=x+14+i*(w-30)/(n-1)
            add('<rect x="%d" y="%d" width="9" height="%d" fill="%s"/>'%(bx,y,h,c))
K1=["#7b3f00","#111","#111","#7b3f00","#7b3f00"]   # ちゃ くろ くろ ちゃ ちゃ = 1k
K2=["#d11","#111","#111","#7b3f00","#7b3f00"]       # あか くろ くろ ちゃ ちゃ = 2k
# ---- 線 ----
line([(250,200),(760,200)],BR)                                   # VCC->VIN
line([(250,300),(660,300),(660,360),(760,360)],ORG)              # Trig->D14
line([(250,400),(310,400)],GRN); line([(400,400),(540,400),(540,470),(760,470)],BLU)   # Echo->1k->node->D33  (node at (540,470))
line([(540,470),(540,520)],BLU); line([(540,580),(540,640)],BLK)
line([(250,500),(310,500),(310,640),(720,640),(720,483)],BLK)    # GND
line([(720,457),(720,373)],BLK)
line([(720,347),(720,290),(760,290)],BLK)                        # ESP32 GND は y=290
dot(540,470,BLU,10); dot(540,640,BLK,10)
# ---- 抵抗 ----
resistor(310,382,90,36,K1)
text(355,370,"1k（いちキロ）",17,"#111","middle",True)
resistor(522,520,36,60,K2,vertical=True)
text(512,545,"2k（にキロ）",17,"#111","end",True)
text(556,462,"まんなか",16,"#036","start",True)
# ---- センサー ----
add('<rect x="30" y="140" width="220" height="410" rx="18" fill="#bfe8c0" stroke="#2a7a2a" stroke-width="4"/>')
add('<circle cx="66" cy="205" r="28" fill="#cfd4d8" stroke="#555" stroke-width="5"/><circle cx="66" cy="205" r="14" fill="#8a9298"/>')
add('<circle cx="124" cy="205" r="28" fill="#cfd4d8" stroke="#555" stroke-width="5"/><circle cx="124" cy="205" r="14" fill="#8a9298"/>')
text(100,290,"US-015",26,"#124","middle",True); text(100,318,"（きょりセンサー）",14,"#255","middle")
text(100,346,"おと を だして、",14,"#255","middle"); text(100,366,"はねかえりを きく",14,"#255","middle")
for y,c,l,jp in ((200,BR,"VCC","ちゃいろ"),(300,ORG,"Trig","オレンジ"),(400,GRN,"Echo","みどり"),(500,BLK,"GND","くろ")):
    pin(250,y,c)
    text(232,y-4,l,20,"#111","end",True); text(232,y+18,jp,13,"#555","end")
# ---- ESP32 ----
add('<rect x="760" y="140" width="400" height="410" rx="18" fill="#dfe8ff" stroke="#355" stroke-width="4"/>')
text(960,176,"ESP32（きばん）",24,"#124","middle",True)
for y,c,l,sub in ((200,BR,"VIN","（5ボルトが でる）"),(290,BLK,"GND","（マイナス）"),(360,ORG,"D14",""),(470,BLU,"D25","（きばんの もじ。GPIO33）")):
    pin(760,y,c); text(786,y+7,l,22,"#111","start",True)
    if sub: text(850,y+7,sub,14,"#a00")
text(786,325,"・・・ とばす ・・・",14,"#567"); text(786,410,"・・・ D27 D26 D33 は とばす ・・・",14,"#567")
text(960,520,"USB ケーブルで パソコンへ",16,"#730","middle",True)
# ---- 番号 ----
num(520,200,"①"); num(640,640,"②"); num(520,300,"③"); num(300,400,"④",GRN) if False else num(345,440,"④")
# ---- タイトル ----
text(600,44,"うごかしてみよう！ きょりセンサー（US-015）",32,"#124","middle",True)
text(600,76,"ぜんぶで、せんが 4ほん と、ていこうが 2こ です",19,"#555","middle")
# ---- せつめい ----
add('<rect x="30" y="680" width="1130" height="285" rx="16" fill="#fffbe0" stroke="#a80" stroke-width="3"/>')
rows=[("①","ちゃいろの せん：","センサーの VCC → ESP32 の VIN"),
      ("②","くろい せん：","センサーの GND → ESP32 の GND"),
      ("③","オレンジの せん：","センサーの Trig → ESP32 の D14"),
      ("④","みどりの せん：","センサーの Echo → 1k の ていこう → まんなか → ESP32 の「D25」と かいてある ピン")]
for i,(n,a,b) in enumerate(rows):
    y=722+i*38; text(60,y,n,24,"#c00",bold=True); text(100,y,a,20,"#111",bold=True); text(300,y,b,20,"#111")
text(60,884,"まんなか から、2k の ていこうを とおって、GND の くろい せんへ も つなぐ（えの したの ほう）",18,"#111")
text(60,920,"ちゅうい！ ていこうの うえは「1k」＝ ちゃ・くろ・くろ・ちゃ・ちゃ、したは「2k」＝ あか・くろ・くろ・ちゃ・ちゃ。 まちがえない！",16,"#a00",bold=True)
text(60,946,"みどりの せんを、ESP32 に そのまま つなぐのは だめ！（こわれる ことが ある）",16,"#a00",bold=True)
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, WenQuanYi Zen Hei, Hiragino Sans, Yu Gothic, sans-serif"><rect width="%d" height="%d" fill="#ffffff"/>%s</svg>'%(W,H,W,H,W,H,"\n".join(o))
open("/home/user/GoodCameraApp/HuskyLens2/docs/sonar_kids.svg","w",encoding="utf-8").write(svg)
