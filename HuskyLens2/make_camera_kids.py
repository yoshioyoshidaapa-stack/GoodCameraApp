W,H=1200,890
o=[]
def add(s): o.append(s)
def line(pts,col,w=8):
    d=" ".join(("M" if i==0 else "L")+"%d %d"%p for i,p in enumerate(pts))
    add('<path d="%s" fill="none" stroke="%s" stroke-width="%d" stroke-linejoin="round" stroke-linecap="round"/>'%(d,col,w))
def text(x,y,s,size=18,col="#111",anchor="start",bold=False):
    add('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'%(x,y,size,col,anchor,' font-weight="bold"' if bold else "",s))
def pin(x,y,c): add('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="#000" stroke-width="3"/>'%(x,y,c))
def num(x,y,n,c="#c00"):
    add('<circle cx="%d" cy="%d" r="16" fill="#fff" stroke="%s" stroke-width="4"/>'%(x,y,c)); text(x,y+7,n,19,c,"middle",True)
def box(x,y,w,h,fill,stroke,title):
    add('<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="4"/>'%(x,y,w,h,fill,stroke)); text(x+w//2,y+30,title,22,"#123","middle",True)
BLK="#222"; GRN="#1aa83c"; BLU="#1e5fe0"; USB="#7a3fb0"
box(30,110,330,300,"#eaf7ea","#363","HuskyLens2 の でんげんボード")
box(30,450,330,110,"#fff4d6","#a60","モバイルバッテリー")
box(800,110,360,300,"#e4e9ff","#355","ESP32 (きばん)")
for y,c,lab,key in ((190,BLK,"くろ GND",1),(250,BLU,"あお SCL",2),(310,GRN,"みどり SDA",3)):
    pin(360,y,c); text(345,y+6,lab,19,"#111","end",True)
for y,c,lab in ((190,BLK,"GND"),(250,BLU,"D22"),(310,GRN,"D21")):
    pin(800,y,c); text(822,y+7,lab,22,"#111","start",True)
line([(360,190),(800,190)],BLK); line([(360,250),(800,250)],BLU); line([(360,310),(800,310)],GRN)
num(580,190,"①"); num(580,250,"②"); num(580,310,"③")
text(580,350,"(あかい せんは つなぎません)",17,"#a00","middle",True)
line([(195,450),(195,380)],USB,10); num(195,415,"④",USB)
text(205,375,"USB-C",15,USB,"start",True)
text(195,520,"口③ に USB で つなぐ",19,"#520","middle",True)
text(195,545,"(口①=ESP32  口②=サーボ)",15,"#520","middle")
text(990,360,"・・・ サーボ と きょりセンサーは そのまま ・・・",14,"#666","middle")
add('<rect x="30" y="600" width="1130" height="262" rx="16" fill="#fffbe0" stroke="#a80" stroke-width="4"/>')
L=[("①","でんげんボードの「くろ GND」→ ESP32 の「GND」"),
   ("②","「あお SCL」→ ESP32 の「D22」"),
   ("③","「みどり SDA」→ ESP32 の「D21」"),
   ("④","でんげんボードの USB-C → バッテリーの 口③(HuskyLens2 は、ここから でんきを もらう)")]
y=645
for n,t in L:
    text(60,y,n,26,"#c00","start",True); text(105,y,t,19); y+=44
text(60,y+10,"ちゅうい! HuskyLens2 を さきに 起動(でんげんを いれる)して、あとから ESP32 の USB を さす。",17,"#a00")
text(600,34,"つぎの ステップ: カメラ (HuskyLens2)",30,"#123","middle",True)
text(600,58,"(サーボ と きょりセンサーは そのまま。 カメラを たす)",17,"#456","middle")
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Noto Sans CJK JP, sans-serif"><rect width="%d" height="%d" fill="#fff"/>%s</svg>'%(W,H,W,H,W,H,"".join(o))
open("docs/camera_kids.svg","w",encoding="utf-8").write(svg)
