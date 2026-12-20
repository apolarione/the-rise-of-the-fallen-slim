# Patch 22: Surcharge (BIBLE-SF.md § 3) + robot polish (§ 4) + designer fixes
# (bigger Plasma/Bio cell icons, station header icon, chip glyph on PIRATER).
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)

# ---------- cell icons: same footprint as the flake (15x15), readable in greyscale
rep("sprite('......3....../...0.111.0.../....11221..../..112222211../.01223332210./.12233433221./3123344433213/.12233433221./.01223332210./..112222211../....11221..../...0.111.0.../......3......',['#cb303e','#ff5a3a','#ff922f','#ffdf54','#fffad9'])",
    "sprite('.......3......./.......2......./.......2......./.3...11211...3./..2.1222221.2../...223333322.../...123444321.../...223444322.../...123444321.../...123333321.../..22122222122../.3...11211...3./.......2......./.......2......./.......3.......',['','#cb303e','#ff6a2a','#ffc23a','#fffad9'])")
rep("sprite('......1....../....11211..../..112222211../.12223232221./.12233333221./.12333443321./.12234443221./.12333443321./.12233333221./.12223232221./..112222211../....11211..../......1......',['','#1f6b2c','#62d65a','#b4f59a','#f4ffe0'])",
    "sprite('.......1......./.....11311...../...113343211.../..11333422211../.1333334222221./.1333324222221./.1333224222221./.1332244422221./.1324442444221./.1244222224421./.1442222222441./..11222222211../...112222211.../.....11211...../.......1.......',['','#164f22','#3fae46','#8fe57a','#f4ffe0'])")

# ---------- PIRATER orb: chip glyph instead of the star
rep("const sigils=[","const CHIP='...1.1.1.1.../...1.1.1.1.../.11111111111./.1.........1./111.11111.111/.1..1...1..1./111.1...1.111/.1..1...1..1./111.11111.111/.1.........1./.11111111111./...1.1.1.1.../...1.1.1.1...'\nconst sigils=[")
t=t.replace("orb('capture','Pirater',272,sigils[1])","orb('capture','Pirater',190,CHIP)")
assert "orb('capture','Pirater',272" not in t

# ---------- header icon: three stacked station modules, current one lit cyan
i=t.index("function tower(){");j=t.index("\n}\n",i)+3
body=t[i:j];k=body.index(" g.clearRect(0,0,40,44)")
t=t[:i]+body[:k]+""" g.clearRect(0,0,40,44);const box=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)}
 box(16,0,1,5,'#a3afbf');box(15,0,3,1,S.p?'#ff3b5c':'#5ff3ff')
 box(15,4,3,40,'#2c3440');box(16,4,1,40,'#46505f')
 for(let j=0;j<3;j++){const y=6+j*12,on=S.p&&j===2-S.r,done=S.p&&(j>2-S.r||S.camp)
  box(5,y,23,11,'#07090d');box(6,y+1,21,9,on?'#1f8fa0':'#2c3440');box(6,y+1,21,1,on?'#5ff3ff':'#6b7789');box(6,y+9,21,1,'#1b212b')
  for(const x of[8,13,18,23]){box(x,y+4,3,3,on?'#d8fdff':done?'#3fd6e8':'#1b212b')}
  box(1,y+3,4,5,'#46505f');box(28,y+3,4,5,'#46505f');box(0,y+2,1,7,on?'#5ff3ff':'#6b7789');box(32,y+2,1,7,on?'#5ff3ff':'#6b7789')
  if(on)for(let i=0;i<5;i++)box(34+i,y+5-i,1,i*2+1,'#5ff3ff')}
}
"""+t[j:]

# ---------- HUD: Surcharge bar under Pod's HP
rep('<div class="side"><span id="sname">Pod</span><div class="bar"><i id="life"></i></div><span class="num" id="hp"></span></div>',
    '<div class="side"><span id="sname">Pod</span><div class="bar"><i id="life"></i></div><span class="num" id="hp"></span><div class="chg" title="Surcharge"><i id="charge"></i><span>Surcharge</span></div></div>')
rep("</style>",""".chg{position:relative;height:9px;margin-top:3px;border-radius:2px;background:#0d1016;border:1px solid #5ff3ff33;overflow:hidden}
.chg i{display:block;height:100%;width:0;background:linear-gradient(#d8fdff,#3fd6e8);transition:width .3s ease}
.chg span{position:absolute;inset:0;font:700 7px/8px ui-monospace,Menlo,monospace;letter-spacing:1px;text-transform:uppercase;color:#d8fdffcc;padding-left:3px;text-shadow:0 1px #000}
.chg.full{border-color:#5ff3ff;box-shadow:0 0 8px #5ff3ff}.chg.full i{animation:chg .5s infinite alternate}@keyframes chg{to{filter:brightness(1.6)}}
</style>""")
rep("$('life').style.width=100*life/S.max+'%'","$('life').style.width=100*life/S.max+'%'\n {const v=Math.min(1,(S.charge||0)/CHARGE_MAX),ch=$('charge');ch.style.width=100*v+'%';ch.parentNode.classList.toggle('full',v>=1);ch.parentNode.style.visibility=S.p||foe?'visible':'hidden'}")

# ---------- charge: cells of the equipped core element
rep("  for(let t=0;t<4;t++)if(count[t]){","  if(count[S.aff])S.charge=Math.min(CHARGE_MAX,(S.charge||0)+count[S.aff])\n  for(let t=0;t<4;t++)if(count[t]){")

# ---------- the shot: at the start of the next move's resolution
rep("async function trySwap(a,b){","""const CHARGE_MAX=12
function rampTone(){if(muted||!window.AudioContext)return;audio??=new AudioContext();if(audio.state==='suspended')audio.resume()
 const t0=audio.currentTime,o=audio.createOscillator(),v=audio.createGain();o.type='sawtooth';o.frequency.setValueAtTime(200,t0);o.frequency.exponentialRampToValueAtTime(900,t0+.5)
 v.gain.setValueAtTime(.001,t0);v.gain.exponentialRampToValueAtTime(.06,t0+.1);v.gain.exponentialRampToValueAtTime(.001,t0+.55);o.connect(v).connect(audio.destination);o.start(t0);o.stop(t0+.6)}
async function overcharge(){
 S.charge=0;hud();view.robotAct=4;view.slimAtk=performance.now();rampTone()
 await wait(Math.round((200+70+70+60+60+80+60*18)/ROBOT_SPD[4]))
 tone(80,.35,'square',.08);buzz(40);view.shake=performance.now()+260
 let dmg=Math.round((10+3*Math.max(1,S.p))*(foe.weak===S.aff?2:1));if(foe.ab==='resist'&&S.aff!==foe.weak)dmg=Math.ceil(dmg/4)
 const fyy=GY-foe.pic.height*foe.s-(foe.fly?14:0)-16
 foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);view.hit=performance.now()
 burst(...foeCenter(),ELEM[S.aff].fx,22);float(foeX(),GY-48,'Tir chargé !','#5ff3ff',1);float(foeX(),GY-32,'−'+dmg,ELEM[S.aff].fx,1);hud()
 await wait(350)
}
async function trySwap(a,b){""")
rep(" if(wolfUp())hitFoe(GAROU,-1)\n await resolve([a,b])"," if((S.charge||0)>=CHARGE_MAX&&foe.hp>0)await overcharge()\n if(wolfUp())hitFoe(GAROU,-1)\n await resolve([a,b])")
# one-time coach tip at the first full gauge
rep(" save();busy=false;hud();armHint()\n if(!S.p&&tick)"," save();busy=false;hud();armHint()\n if((S.charge||0)>=CHARGE_MAX&&!(G.learn??={}).charge){G.learn.charge=1;save();coach('<b>Surcharge pleine !</b><br>Ton prochain coup déclenche un <b>tir chargé</b>.<p>Les cellules de ton noyau remplissent la jauge.</p>')}\n if(!S.p&&tick)")
# reset at the recharge station (death resets via newRun's fresh S)
rep("async function goCamp(){await campfire();","async function goCamp(){S.charge=0;await campfire();")

# ---------- robot polish: muzzle flash, core-coloured beam, smaller paler shadow
rep("[X,18],[Y,26]]){c.beginPath();c.ellipse(a,GY,r,4,0,0,7);c.fill()}","[Y,26]]){c.beginPath();c.ellipse(a,GY,r,4,0,0,7);c.fill()}\n c.fillStyle='#0b0e1466';c.beginPath();c.ellipse(X+(wolfUp()?7:0),GY,10,2.5,0,0,7);c.fill()")
rep("""  c.drawImage(sh,f*SW,row*SH,SW,SH,Math.round(X+(wolfUp()?7:0)-w/2+Math.sin(hop*Math.PI)*6),Math.round(GY-1-63*k-Math.sin(hop*Math.PI)*10),w,h)
  c.imageSmoothingEnabled=false}""","""  const ox=Math.round(X+(wolfUp()?7:0)-w/2+Math.sin(hop*Math.PI)*6),oy=Math.round(GY-1-63*k-Math.sin(hop*Math.PI)*10)
  c.drawImage(sh,f*SW,row*SH,SW,SH,ox,oy,w,h)
  if(row===3&&f>=5&&f<=31&&Math.floor(now/60)%2){c.fillStyle='#ffffff';c.fillRect(Math.round(ox+55*k),Math.round(oy+21*k),3,2);c.fillRect(Math.round(ox+56*k),Math.round(oy+20*k),1,4)}
  if(row===4&&f>=24&&f<=44&&foe&&view.a>0){const bx0=ox+62*k,by0=oy+28*k,[tx]=[Y],ty=GY-Math.min(40,foe.pic.height*foe.s*.5)-(foe.fly?14:0),fl=.6+.4*Math.sin(now/30),col=ELEM[S.aff].fx
   c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.35*fl;c.strokeStyle=col;c.lineWidth=7;c.beginPath();c.moveTo(bx0,by0);c.lineTo(tx,ty);c.stroke()
   c.globalAlpha=.9;c.lineWidth=2.5;c.stroke();c.strokeStyle='#ffffff';c.lineWidth=1;c.stroke();c.restore()
   c.fillStyle='#ffffff';c.fillRect(Math.round(bx0)-1,Math.round(by0)-2,3,4)}
  c.imageSmoothingEnabled=false}""")

# ---------- no console noise: vibrate only after a real user gesture
rep("const buzz=ms=>{try{navigator.vibrate?.(ms)}catch(e){}}","const buzz=ms=>{try{if(navigator.userActivation?.hasBeenActive!==false)navigator.vibrate?.(ms)}catch(e){}}")

rep("bd.textContent=G.stars?p+' %':'0 ★'","bd.textContent=G.stars?p+' %':'0 puce'")
open('template.html','w').write(t);print('ok22')
