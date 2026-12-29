W,H=1200,1000
o=[]
def add(s): o.append(s)
def line(pts,col,w=8):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>'%(d,col,w))
def text(x,y,s,size=18,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def dot(x,y,c="#111",r=8): add('<circle cx="%d" cy="%d" r="%d" fill="%s"/>'%(x,y,r,c))
def pin(x,y,c): add('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="#000" stroke-width="3"/>'%(x,y,c))
def num(x,y,n,c="#c00"):
    add('<circle cx="%d" cy="%d" r="16" fill="#fff" stroke="%s" stroke-width="4"/>'%(x,y,c)); text(x,y+7,n,19,c,"middle",True)
def box(x,y,w,h,fill,stroke,title,ty=None):
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="4"/>'%(x,y,w,h,fill,stroke))
    text(x+w//2,(ty or y+30),title,22,"#123","middle",True)
RED="#d11"; BLK="#222"; ORG="#f08000"; BRN="#8a5a2b"
RAIL_R=330; RAIL_B=380
# ---- 箱 ----
box(30,290,210,190,"#f3e9ff","#639","USB たんしだい")
text(135,455,"(口② の USB に さす)",14,"#306","middle")
box(330,110,180,140,"#fff0f0","#a33","ひだり サーボ")
box(550,110,180,140,"#fff0f0","#a33","みぎ サーボ")
box(820,110,340,360,"#e4e9ff","#355","ESP32 (きばん)")
text(990,455,"USB ケーブルで パソコンへ",15,"#620","middle")
# ---- ブレッドボードの 列(レール) ----
def hline_gaps(y,x0,x1,gaps,col,w=10):
    xs=[x0]
    for g in gaps: xs+= [g-14,g+14]
    xs.append(x1)
    for i in range(0,len(xs),2): line([(xs[i],y),(xs[i+1],y)],col,w)
hline_gaps(RAIL_R,290,780,[470,690],RED)
line([(290,RAIL_B),(780,RAIL_B)],BLK,10)
text(335,RAIL_R-16,"赤い列 (+5V)",17,RED,"start",True); text(335,RAIL_B+30,"黒い列 (GND)",17,BLK,"start",True)
# ---- 端子台 -> 列 ----
pin(240,RAIL_R,RED); text(228,RAIL_R+6,"+5V",16,RED,"end",True); line([(240,RAIL_R),(290,RAIL_R)],RED,8)
pin(240,RAIL_B,BLK); text(228,RAIL_B+6,"GND",16,BLK,"end",True); line([(240,RAIL_B),(290,RAIL_B)],BLK,8)
# ---- サーボ 電源 ----
for sx,name in ((330,"ひだり"),(550,"みぎ")):
    rx,bx=sx+40,sx+140
    line([(rx,250),(rx,RAIL_R)],RED,8); pin(rx,250,RED); dot(rx,RAIL_R,RED,9)
    line([(bx,250),(bx,RAIL_B)],BRN,8); pin(bx,250,BRN); dot(bx,RAIL_B,BLK,9)
    text(rx,236,"あか",14,RED,"middle",True); text(bx,236,"ちゃ",14,BRN,"middle",True)
# ---- サーボ 信号 ----
pin(420,110,ORG); pin(640,110,ORG)
line([(420,110),(420,70),(800,70),(800,150),(820,150)],ORG,8)
line([(640,110),(640,90),(780,90),(780,200),(820,200)],ORG,8)
text(432,100,"だいだい",14,ORG,"start",True); text(652,104,"だいだい",14,ORG,"start",True)
# ---- ESP32 ピン ----
for y,c,lab in ((150,ORG,"D27"),(200,ORG,"D26"),(420,BLK,"GND")):
    pin(820,y,c); text(842,y+7,lab,20,"#111","start",True)
text(842,300,"・・・ ほかの せんは そのまま ・・・",14,"#666")
text(842,322,"(きょりセンサーの せんも つけたまま)",13,"#666")
# ESP32 GND -> 黒い列
line([(820,420),(780,420),(780,RAIL_B),(770,RAIL_B)],BLK,8); dot(780,RAIL_B,BLK,9)
# ---- コンデンサ ----
line([(740,RAIL_R),(740,348)],RED,6); line([(740,362),(740,RAIL_B)],BLK,6); dot(740,RAIL_R,RED,8); dot(740,RAIL_B,BLK,8)
add('<line x1="722" y1="348" x2="758" y2="348" stroke="#111" stroke-width="5"/><line x1="722" y1="362" x2="758" y2="362" stroke="#111" stroke-width="5"/>')
text(690,418,"コンデンサ",15,"#a00","middle",True)
text(766,346,"+",18,RED,"start",True)
# ---- 番号 ----
num(265,RAIL_R-34,"①"); num(752,300,"②") if False else None
num(740,292,"②")
num(420,185,"③"); num(640,185,"④")
num(800,KEY:=300,"⑤") if False else None
num(795,395,"⑤")
# ---- 説明 ----
add('<rect x="30" y="520" width="1130" height="450" rx="16" fill="#fffbe0" stroke="#a80" stroke-width="4"/>')
L=[("①","USB たんしだいの「+5V」→ 赤い列 /「GND」→ 黒い列  (まだ バッテリーは さしません)"),
   ("②","コンデンサを、赤い列と 黒い列の あいだに さす。 足の ながい ほうが + (赤い列がわ)。 むきを まちがえない!"),
   ("③","ひだりサーボ:  あか → 赤い列 / ちゃ → 黒い列 / だいだい → ESP32 の「D27」"),
   ("④","みぎサーボ:  あか → 赤い列 / ちゃ → 黒い列 / だいだい → ESP32 の「D26」"),
   ("⑤","ESP32 の「GND」→ 黒い列 (これを わすれると、サーボが へんな うごきを する)")]
y=565
for n,t in L:
    text(60,y,n,26,"#c00","start",True); text(105,y,t,19); y+=46
text(60,y+10,"でんきを いれる じゅんばん",21,"#111","start",True)
text(60,y+46,"1) くるま(しゃりん)を うかせる   2) ESP32 の USB を パソコンへ   3) さいごに バッテリーの アダプタを さす",18)
text(60,y+84,"ちゅうい! あかい列と 黒い列が くっついて いないか、でんきを いれる まえに かくにん。",17,"#a00")
text(60,y+114,"サーボは「走行 入」(BOOT ボタン 1.5秒いじょう)にするまで うごきません。",17,"#a00")
text(600,34,"つぎの ステップ: サーボ 2こ と でんげん",30,"#123","middle",True)
text(600,58,"(きょりセンサーは そのまま。 サーボを たす)",17,"#456","middle")
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, sans-serif"><rect width="%d" height="%d" fill="#fff"/>%s</svg>'%(W,H,W,H,W,H,"".join(o))
open("docs/servo_kids.svg","w",encoding="utf-8").write(svg)
