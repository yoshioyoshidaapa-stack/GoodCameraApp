# サーボ1個の試験の、つなぎ方の図を作るプログラム。 実行: python3 make_servo_test_diagram.py
W,H=1100,720
o=[]
def add(s): o.append(s)
def line(pts,col,w=4,dash=None):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round"%s/>'%(d,col,w,(' stroke-dasharray="%s"'%dash) if dash else ""))
def text(x,y,s,size=14,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def box(x,y,w,h,fill,stroke,title,sub=None):
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-width="2"/>'%(x,y,w,h,fill,stroke))
    text(x+w/2,y+26,title,17,"#123","middle",True)
    if sub: text(x+w/2,y+46,sub,12,"#444","middle")
def dot(x,y,c="#111"): add('<circle cx="%d" cy="%d" r="6" fill="%s"/>'%(x,y,c))
RED="#d11"; BLK="#222"; ORG="#f08000"; BRN="#7a4a1a"; USBC="#7a3fb0"
# ---- boxes ----
text(550,34,"サーボ1個の試験：つなぎ方（電源を切った状態で）",24,"#123","middle",True)
text(550,58,"設計図です。実機では未確認。線の色は、図の中でだけ意味があります。",13,"#a00","middle")
box(40,110,220,140,"#f3e9ff","#639","USB 端子台アダプタ","バッテリーの USB-A の口に差す")
text(56,190,"V+（一番上）",15,RED,"start",True); text(56,222,"−（一番下）",15,"#111","start",True)
text(56,243,"D−・D+ は、何もつながない",12,"#639")
add('<rect x="380" y="100" width="260" height="290" rx="12" fill="#ffe3e3" stroke="#c44" stroke-width="3"/>')
text(510,124,"ブレッドボード（赤い小さな板）",15,"#a22","middle",True)
add('<rect x="380" y="170" width="70" height="150" rx="6" fill="#fff" stroke="#d11" stroke-width="3"/>')
text(415,200,"グループA",14,RED,"middle",True); text(415,220,"＝ +5V",14,RED,"middle",True)
text(415,250,"縦に5つ",12,"#555","middle"); text(415,266,"つながった穴",12,"#555","middle")
add('<rect x="550" y="170" width="70" height="150" rx="6" fill="#fff" stroke="#222" stroke-width="3"/>')
text(585,200,"グループB",14,"#111","middle",True); text(585,220,"＝ GND",14,"#111","middle",True)
text(585,250,"縦に5つ",12,"#555","middle"); text(585,266,"つながった穴",12,"#555","middle")
add('<rect x="480" y="225" width="40" height="40" rx="8" fill="#223" stroke="#000" stroke-width="2"/>')
text(500,250,"470",11,"#fff","middle",True)
text(500,284,"コンデンサ",11,"#a00","middle"); text(500,298,"+足→A  −足→B",11,"#a00","middle")
box(760,100,290,160,"#fff0f0","#a33","サーボ（SG90-HV）1個","机にテープで固定。羽根は付けない")
text(772,175,"赤（+）→ グループA",14,RED,"start",True); text(772,203,"茶（−）→ グループB",14,BRN,"start",True); text(772,231,"橙（信号）→ ESP32 の GPIO25",13,ORG,"start",True)
add('<rect x="380" y="430" width="340" height="140" rx="10" fill="#eef3ff" stroke="#355" stroke-width="2"/>')
text(400,500,"ESP32 基板",17,"#123","start",True); text(400,522,"USB でパソコンにつなぐ（電気は、パソコンから）",12,"#444")
add('<circle cx="700" cy="430" r="7" fill="#ff8c00" stroke="#000"/>'); text(688,456,"GPIO25",14,"#111","end",True)
add('<circle cx="585" cy="430" r="7" fill="#222" stroke="#000"/>'); text(597,456,"GND",14,"#111","start",True)
box(800,450,240,100,"#eee","#666","パソコン","ESP32 の USB-C へ（電気と、プログラム）")
text(40,610,"① 電気は、バッテリー → 端子台 → ブレッドボード → サーボ",13,"#111")
text(40,638,"② ESP32 の GND も、グループB（GND）につなぐ。",13,"#a00")
text(40,658,"　 つなぎ忘れると、サーボが暴れる。",13,"#a00")
text(40,686,"③ 順番：配線 → 見直し → ESP32 の USB → バッテリー差す",13,"#111")
text(40,706,"　 外すとき：バッテリーを先に外す",13,"#111")
# ---- wires (boxes の上に重ねる) ----
line([(260,185),(330,185),(330,200),(380,200)],RED)                  # adapter V+ -> group A
line([(260,222),(300,222),(300,360),(585,360),(585,320)],BLK)        # adapter - -> group B
line([(760,155),(415,155),(415,170)],RED,3)                          # servo red -> A
line([(760,200),(620,200)],BRN,3)                                    # servo brown -> B
line([(760,235),(700,235),(700,430)],ORG,3,"8 4")                    # servo signal -> GPIO25
line([(585,430),(585,320)],BLK,3)                                    # ESP32 GND -> B
line([(450,245),(480,245)],RED,3); line([(520,245),(550,245)],BLK,3)  # capacitor legs
line([(720,500),(800,500)],USBC,5)                                   # USB
dot(380,200,RED); dot(415,170,RED); dot(620,200,BLK); dot(585,320,BLK); dot(585,360,BLK)

svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, WenQuanYi Zen Hei, Hiragino Sans, Yu Gothic, sans-serif"><rect width="%d" height="%d" fill="#fff"/>%s</svg>'%(W,H,W,H,W,H,"\n".join(o))
open("docs/servo_test_setup.svg","w",encoding="utf-8").write(svg)
