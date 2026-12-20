# Patch 21: SF interface (BIBLE-SF.md § 5). Grey-blue palette + cyan neon,
# monospace titles instead of SlimSerif, console board frame (frameArt),
# scanlines, station fallback background, SF scenery() for the new rooms.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
def cut(start,end,new):
  global t;i=t.index(start);j=t.index(end,i);t=t[:i]+new+t[j:]

MONO='ui-monospace,Menlo,Consolas,monospace'
# --- typography: drop the gothic font (no font file embedded any more)
rep("@font-face{font-family:SlimSerif;src:url(data:font/ttf;base64,__FONT__) format('truetype')}\n","")
t=t.replace('SlimSerif,Georgia,serif',MONO).replace("px SlimSerif,serif'","px "+MONO+"'")
assert 'SlimSerif' not in t,'SlimSerif left'
rep('<meta name="theme-color" content="#0c0b1b">','<meta name="theme-color" content="#1a1d26">')

# --- CSS overrides (appended last so they win)
CSS="""
/* ---------- SF skin (patch21) ---------- */
:root{--bg:#1a1d26;--panel:#2f3542;--line:#4a5466;--gold:#ffb43a;--txt:#e8f1ff;--mute:#8fa0b8;--neon:#5ff3ff;--mono:"""+MONO+"""}
body{background:radial-gradient(ellipse at 50% 20%,#2b303c,transparent 75%),linear-gradient(#1a1d26,#2b303c)}
body:before{background:radial-gradient(#cfefff66 1px,transparent 1.4px) 0 0/143px 131px,radial-gradient(#5ff3ff40 1px,transparent 1px) 33px 61px/211px 167px}
.pill{border-radius:6px;box-shadow:inset 0 -3px #00000059,inset 0 1px #ffffff12}
#stage{color:var(--neon)}#stage small{color:var(--mute)}
#arena{border-radius:8px;border-color:#4a5466;box-shadow:0 0 0 1px #0b0e14,0 0 14px #5ff3ff22,0 6px 20px #0008}
#arena:after{content:'';position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(#000 0 1px,transparent 1px 2px);opacity:.06;z-index:2}
.hud{background:linear-gradient(#11141bdd,transparent);z-index:3}
.bar{border-radius:2px;background:#0d1016;border-color:#5ff3ff33}.bar i{border-radius:1px;background:linear-gradient(#9ff8ff,#2bc6d8)}
.num{color:#bcd0e6}
#room{color:var(--neon)}
#tip .i{border-color:#4a5466;color:#bcd0e6}
.pick button.on{border-color:var(--neon);box-shadow:0 0 0 2px #5ff3ff55,inset 0 -3px #0006}.pick em{background:var(--neon);color:#062a30}
.pick button,.dx,.it,.loot,.space{background:#1f2430;border-color:#4a5466}.pick span,.dx span{color:var(--mute)}
.space.current{border-color:var(--neon);color:var(--neon);box-shadow:0 0 7px #5ff3ff55}
#relic footer button:enabled:hover .orb,#relic footer button:focus-visible .orb{filter:drop-shadow(0 0 6px var(--neon))}
@keyframes pulse{from{filter:drop-shadow(0 0 4px #5ff3ff)}to{filter:brightness(1.35) drop-shadow(0 0 11px #5ff3ff)}}
.badge{color:#062a30;background:var(--neon);border-color:#d8fdff;box-shadow:0 2px 0 #1f8fa0}
dialog{background:#2f3542;border-color:#4a5466;border-radius:6px;box-shadow:0 0 0 1px #0b0e14,0 0 24px #5ff3ff1f,0 20px 60px #000c}
dialog::backdrop{background:#0b0e14d8}
dialog h2{color:var(--neon);font:700 22px/1.15 var(--mono);text-transform:uppercase;letter-spacing:1px}
dialog .body{font:500 15px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#d6e2f2}
dialog button{font:700 14px/1.2 var(--mono);text-transform:uppercase;letter-spacing:1px;border-radius:4px;background:#262c3a}
dialog button.primary{background:linear-gradient(#9ff8ff,#3fd6e8);color:#062a30;border-color:#d8fdff;box-shadow:inset 0 -4px #1f8fa0}
dialog .say{color:var(--mute)}.camp h3,dialog>h3{color:var(--neon);font-family:var(--mono)}.purse{color:var(--gold)}.shop .pr{color:var(--gold)}
.nest button{background:radial-gradient(ellipse at 50% 100%,#5ff3ff26,transparent 70%),var(--panel)}
.new{background:var(--neon);color:#062a30!important}.note{color:var(--neon)}
dialog.title::backdrop{background:radial-gradient(#252b38ee,#0b0e14f8)}
dialog.title .body{font:15px/1.45 system-ui,sans-serif;color:#d6e2f2}dialog.title .body b{color:var(--neon)}
dialog.title button.primary{font:700 17px var(--mono);letter-spacing:2px;text-transform:uppercase}
dialog.title button.skipt{font:13px var(--mono);color:var(--mute)}
.tlogo{margin:0 auto 18px;font:900 clamp(34px,11vw,54px)/.95 var(--mono);letter-spacing:2px;color:#e8f1ff;text-align:center;text-shadow:0 0 6px #5ff3ff,0 0 18px #5ff3ff88,0 3px 0 #1f8fa0;animation:logoIn .9s cubic-bezier(.2,1.4,.4,1) both,logoBob 4s 1s ease-in-out infinite,flick 5s 2s infinite}
.tlogo small{display:block;font-size:.34em;letter-spacing:6px;color:var(--neon);margin-bottom:8px;text-shadow:0 0 6px #5ff3ff88}
.tlogo b{color:var(--neon)}
@keyframes flick{0%,96%,100%{opacity:1}97%{opacity:.55}98%{opacity:1}99%{opacity:.7}}
#coach{font:15px/1.35 system-ui,sans-serif}
#coachbg{background:#0b0e14d8}
#coachbg button.ok{font:700 16px var(--mono)!important;letter-spacing:1px;text-transform:uppercase;color:#062a30;background:linear-gradient(#9ff8ff,#3fd6e8);border-color:#0b3a42;box-shadow:0 3px 0 #0b3a42;border-radius:4px}
#banner{font:800 26px/1 var(--mono);letter-spacing:2px;text-transform:uppercase;color:var(--neon);text-shadow:0 0 8px #5ff3ff,0 2px 0 #0b3a42,0 0 14px #000}
.chance{color:var(--neon)}
"""
rep("</style>",CSS+"</style>")

# --- title screen: text logo until the Graphiste ships the POD logo.png
rep("const i=new Image();i.src=SPR.logo;i.className='logo';i.alt='The Rise of the Fallen Pod'",
    "const i=POD_LOGO?Object.assign(new Image(),{src:SPR.logo,className:'logo',alt:'The Rise of the Fallen Pod'}):Object.assign(document.createElement('h1'),{className:'tlogo',innerHTML:'<small>The rise of the</small>Fallen<br><b>Pod</b>'})")
import hashlib
# The old "Fallen Slim" logo is replaced by a text title until spr2/logo.png changes.
SLIM_LOGO_MD5='8f796a66ad462ed3ac7d2277a58aba3d'
pod_logo=hashlib.md5(open('spr2/logo.png','rb').read()).hexdigest()!=SLIM_LOGO_MD5
rep("function intro(){","const POD_LOGO="+('true' if pod_logo else 'false')+"\nfunction intro(){")

# --- metal palette: steel blues + cyan trims (frame, orbs, pixel labels)
rep("const metal=['#090716','#1a142c','#302540','#504363','#81749a','#bcb0d4','#603a34','#aa6938','#e6ac58','#ffe4a0','#fff6cc']",
    "const metal=['#07090d','#1b212b','#2c3440','#46505f','#6b7789','#a3afbf','#0f4f5a','#1f8fa0','#3fd6e8','#5ff3ff','#d8fdff']")

# --- board cells
rep("(r+c)%2?'#1b1734':'#211c3f'","(r+c)%2?'#1f2430':'#262c3a'")

# --- board frame: console chassis (same geometry as the gothic frame)
cut("function frameArt(){","const alphabet={","""function frameArt(){
 const top=21+352,H=top+118,Y=top+48,r=30
 const {block,line,disc,g}=atelier($('metal'),400,H)
 const led=(x,y,on=1)=>{block(x-3,y-3,7,7,0);block(x-2,y-2,5,5,on?7:2);if(on){block(x-1,y-1,3,3,9);block(x-1,y-1,1,1,10)}}
 const rivet=(x,y)=>{block(x-1,y-1,3,3,0);block(x-1,y-1,2,2,4);block(x-1,y-1,1,1,5)}
 block(11,10,378,H-22,0);block(15,14,370,H-32,'#141821')
 block(14,top+5,372,H-top-15,1)
 for(let side of [0,1]){
  g.save();if(side){g.translate(400,0);g.scale(-1,1)}
  ;[0,2,3,4,5,4,3,2,1,0,7,8,0].forEach((c,i)=>{
   block(10+i,11,1,H-23,c);block(11,6+i,190,1,c)
   block(11,top+3+i,190,1,c)
   block(11,H-7-i,190,1,c)
  })
  for(let y=34;y<top-10;y+=22)rivet(16,y)
  for(let y=top+24;y<H-20;y+=22)rivet(16,y)
  // corner plates (chamfered) with a status LED
  for(const y of[10,top+1,H-26]){
   for(let j=0;j<18;j++){const cut=Math.max(0,4-j,j-13);block(8+cut,y+j,26-2*cut,1,j===0?5:j===17?0:j<3?4:3)}
   led(21,y+9,y!==top+1)}
  // vents on the top rail
  for(let x=46;x<180;x+=10){block(x,9,6,4,0);block(x+1,10,4,1,2)}
  g.restore()
 }
 // centre plate on the top rail
 for(let j=0;j<12;j++){const cut=Math.max(0,3-j,j-8);block(176+cut,6+j,48-2*cut,1,j===0?5:j===11?0:3)}
 led(188,12);led(200,12);led(212,12)
 // struts between the orb mounts
 for(let x of [110,200,290]){
  block(x-3,Y-27,7,54,0);block(x-2,Y-26,5,52,3);block(x-2,Y-26,1,52,5);block(x+2,Y-26,1,52,1)
  rivet(x,Y-20);rivet(x,Y+20);led(x,Y)
 }
 // orb mounts: steel rings with a cyan inner rim, rivets around
 for(let x of [65,155,245,335]){
  ;[0,3,4,5,0,2,3,1,7,8,0].forEach((c,i)=>disc(x,Y,r+10-i,c))
  for(let a=0;a<12;a++){const u=x+Math.round(Math.cos(a*Math.PI/6)*(r+5)),v=Y+Math.round(Math.sin(a*Math.PI/6)*(r+5));disc(u,v,1,0);block(u,v,1,1,5)}
  led(x,Y-r-6)
  let ly=top+84
  for(let j=-1;j<=19;j++){
   let cut=Math.max(0,5-Math.min(j,19-j))
   block(x-43+cut,ly+j,87-2*cut,1,0)
   if(j>=0&&j<=18)block(x-42+cut,ly+j,85-2*cut,1,j===0?7:j===18?0:2)
   if(j>0&&j<18)block(x-41+cut,ly+j,83-2*cut,1,1)
  }
 }
}
""")

# --- fallback background (only seen before a room picture is loaded)
cut("const bg=document.createElement('canvas');bg.width=400;bg.height=136","/* ---------- audio ---------- */","""const bg=document.createElement('canvas');bg.width=400;bg.height=136
;(()=>{
 const g=bg.getContext('2d'),rect=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)}
 const sky=g.createLinearGradient(0,0,0,110);sky.addColorStop(0,'#0b0e14');sky.addColorStop(1,'#1f2430');rect(0,0,400,136,sky)
 for(let i=0;i<140;i++)rect(prand(400),prand(90),1,1,prand(4)?'#cfefff88':'#5ff3ffcc')
 for(let x=0;x<400;x+=40){rect(x,0,6,104,'#2c3440');rect(x+1,0,1,104,'#46505f');for(let y=8;y<100;y+=16)rect(x+2,y,2,2,'#6b7789')}
 rect(0,0,400,10,'#2c3440');rect(0,9,400,1,'#5ff3ff55')
 for(let j=0;j<5;j++)for(let x=-j%2*17;x<400;x+=35){const y=104+j*6;rect(x,y,35,6,'#0b0e14');rect(x,y,34,5,['#46505f','#3a4352','#2c3440','#232935','#1b212b'][j]);rect(x,y,34,1,j?'#4a5466':'#5ff3ff66')}
})()

""")

# --- room effects for the SF rooms (400x136 canvas coords)
cut("function scenery(c,t){","function drawArena(now){","""function scenery(c,t){
 const k=S.room,px=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),w,h)}
 if(k===0){const a=.55+.45*Math.max(0,Math.sin(t/700)),l=c.createRadialGradient(200,10,1,200,10,30);l.addColorStop(0,'rgba(255,180,58,'+(.55*a)+')');l.addColorStop(1,'rgba(255,180,58,0)');c.fillStyle=l;c.fillRect(170,0,60,42);px(198,8,5,3,a>.7?'#fff0c8':'#ffb43a')}
 if(k===3)for(let i=0;i<14;i++){const p=((t/2600+i*.37)%1),x=[86,150,262,318][i%4]+Math.sin(t/500+i)*4*p,y=78-p*60,s=2+Math.round(p*5);c.globalAlpha=(1-p)*.35;px(x-s/2,y,s,s,'#c8d2dc');c.globalAlpha=1}
 if(k===4){const s=Math.floor(t/90)%37;if(s<5)for(let i=0;i<6;i++){const a=i*1.1+s,r=s*3+i;px(238+Math.cos(a)*r,72+Math.sin(a)*r*.5+s*s*.4,1,1,i%2?'#ffb43a':'#fff0c8')}}
 if(k===5){for(let i=0;i<10;i++){const x=(i*47+t/60)%440-20;c.globalAlpha=.12+.06*Math.sin(t/900+i);px(x,95+(i%3)*3,46,5,'#bfe9ff');c.globalAlpha=1}
  for(let i=0;i<9;i++){const tw=Math.sin(t/260+i*2.3);if(tw>.75)px(40+i*41+(i*13)%17,62+(i*29)%30,1,1,'#ffffff')}}
 if(k===6)for(let i=0;i<26;i++){const tw=Math.sin(t/(300+i*17)+i);if(tw>.3)px(30+(i*61)%340,6+(i*37)%52,1,1,tw>.85?'#ffffff':'#cfefff99')}
 if(k===8)for(let i=0;i<6;i++){const a=.5+.5*Math.sin(t/380+i*1.4);c.globalAlpha=a;px(120+i*32,28+(i%2)*6,2,2,'#ff3b5c');c.globalAlpha=a*.3;px(119+i*32,27+(i%2)*6,4,4,'#ff3b5c');c.globalAlpha=1}
 for(let i=0;i<22;i++){c.fillStyle='#cfefff';c.globalAlpha=.55;c.fillRect((i*73+Math.floor(t/150))%400,103-(i*41+Math.floor(t/65))%66,1,1)}c.globalAlpha=1
}
""")


# --- lot 2 du Graphiste: teal buttons, light metal panels
t=t.replace('text-shadow:0 1px #4a1008','text-shadow:0 1px #062028')
rep("dialog.parch h2{color:#7a2412}","dialog.parch h2{color:#1f4a66}")
rep("</style>","dialog.parch h2{font:700 22px/1.15 var(--mono);text-transform:uppercase;letter-spacing:1px}dialog.parch button,dialog.title button.primary{color:#e8fbff}\n</style>")

# --- cell icons (BIBLE § 2): plasma orb, cryo flake (kept), ion bolt (kept), bio hex cell
rep("""sprite('......0....../.....100...../.....1100..../..0.11110..../..00112100.0./.00112211000./.01112221110./0011222211100/0112223222110/0122233322210/0122333332210/.12233333221./..122333221../...1122211.../.....111.....',['#cb303e','#ff922f','#ffdf54','#fffad9'])""",
"""sprite('......3....../...0.111.0.../....11221..../..112222211../.01223332210./.12233433221./3123344433213/.12233433221./.01223332210./..112222211../....11221..../...0.111.0.../......3......',['#cb303e','#ff5a3a','#ff922f','#ffdf54','#fffad9'])""")
rep("""sprite('.........1111/.......112221/.....11222221/....122223221/...122232221./..122232221../..12232221.../.12232221..../.1232221...../.132221....../1311111....../13.........../1............',['','#1f6b2c','#62d65a','#d4ffa8'])""",
"""sprite('......1....../....11211..../..112222211../.12223232221./.12233333221./.12333443321./.12234443221./.12333443321./.12233333221./.12223232221./..112222211../....11211..../......1......',['','#1f6b2c','#62d65a','#b4f59a','#f4ffe0'])""")
rep("{name:'Ion',light:'#c991ff',dark:'#4f2299',rim:'#e9d3ff',fx:'#fff07a',out:'#2a0c55'}","{name:'Ion',light:'#ffd84a',dark:'#a8740a',rim:'#fff3b0',fx:'#fff07a',out:'#3a2605'}")
rep("',['','#ffbb40','#fff590'])","',['','#fff7d6','#ffffff'])")

open('template.html','w').write(t);print('ok21')
