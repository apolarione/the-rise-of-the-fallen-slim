# Patch 26 (BIBLE-SF.md § 0.6 ter): dodge by sliding left or right, and the
# Dynamo, a permanent upgrade that slowly refills the Puissance gauge.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)

# ---------- dodge both ways
rep("if(press.x-press.last>8&&!press.ext)","if(Math.abs(press.x-press.last)>8&&!press.ext)")
rep("press.last=x;if(press.x-x<22)return\n const p=press;","press.last=x;if(Math.abs(press.x-x)<22)return\n const p=press;p.dir=x>p.x?1:-1;")
rep("atk.ok=k;","atk.ok=k;view.dodgeDir=p.dir||-1;")
rep("if(e.key==='ArrowLeft'&&foeTurn){pressDown(0);pressMove(-99,0)}","if((e.key==='ArrowLeft'||e.key==='ArrowRight')&&foeTurn){e.preventDefault();pressDown(0);pressMove(e.key==='ArrowLeft'?-99:99,0)}")
# to the right, Pod slips forward under the strike
rep("Math.round(X-w/2+Math.sin(hop*Math.PI)*6)","Math.round(X-w/2+Math.sin(hop*Math.PI)*6+(row===6&&view.dodgeDir>0?Math.sin(Math.min(1,(now-view.slimAtk)/ROBOT_T[6])*Math.PI)*30:0))")
rep("'◀ glisse : esquive · appuie : défense'","'◀ glisse ▶ : esquive · appuie : défense'")
rep("<b>◀ glisse à gauche</b> : esquive, 0 dégât","<b>◀ glisse ▶</b> à gauche ou à droite : esquive, 0 dégât")
rep("<b>glisse à gauche</b> pour esquiver","<b>glisse à gauche ou à droite</b> pour esquiver")

# ---------- Dynamo
rep("let wantShot=null\n","""// at most one notch between two swaps: S.dyn counts it and is saved with the run
const DYN_S=[0,40,30,20],DYN_PRICE=[40,90,160]
let dynAt=0,dynSave=0,dynHud=0
const dynOn=()=>G.dyn>0&&S&&S.p>0&&foe&&foe.hp>0&&!busy&&!foeTurn&&!S.camp&&!document.hidden&&!$('modal').open&&!$('coach').classList.contains('show')&&(S.dyn||0)<PW_NOTCH&&pwOf().pts<PW_MAX
function dynamo(now){
 const dt=Math.min(100,now-dynAt);dynAt=now;if(!(dt>0)||!dynOn())return
 const w=pwOf(),was=notches(),s=w.by.reduce((a,b)=>a+b),g=Math.min(PW_NOTCH*dt/1000/DYN_S[G.dyn],PW_NOTCH-(S.dyn||0),PW_MAX-w.pts)
 S.dyn=(S.dyn||0)+g;w.pts+=g;if(PW_NOTCH-S.dyn<1e-6)w.pts=+w.pts.toFixed(4)
 if(s>0)w.by=w.by.map(v=>v*(s+g)/s);else w.by[w.last]+=g
 const up=notches()>was||S.dyn>=PW_NOTCH
 if(up||now-dynHud>200){dynHud=now;ctlHud(false)}
 if(up||now-dynSave>1000){dynSave=now;save()}
}
let wantShot=null
""")
rep("function loop(now){stepTweens(now);","function loop(now){stepTweens(now);if(S)dynamo(now);")
rep(" if(wolfUp())hitFoe(GAROU,-1)\n","") if t.count(" if(wolfUp())hitFoe(GAROU,-1)\n") else None
rep(" await resolve([a,b])"," S.dyn=0;await resolve([a,b])")
rep("draw('Acheté : '+it.name+' !')}\n   sh.append(b)})\n","""draw('Acheté : '+it.name+' !')}
   sh.append(b)})
  {const L=G.dyn||0,pr=DYN_PRICE[L],b=document.createElement('button');b.disabled=L>=3||G.gold<pr
   b.innerHTML=img(ICON_URL[2],22)+'<span><b>Dynamo '+(L>=3?'niv. 3':'niv. '+(L+1))+'</b><small>'+(L>=3?'Puissance : 1 cran en 20 s':'Permanent · Puissance : 1 cran en '+DYN_S[L+1]+' s')+',<br>au plus 1 entre deux échanges</small></span><em class="pr">'+(L>=3?'max':img(COIN_URL,12)+' '+pr)+'</em>'
   b.onclick=()=>{if(L>=3||G.gold<pr)return;G.gold-=pr;G.dyn=L+1;tone(880,.1);tone(1320,.15,'triangle',.08,.08);save();hud();draw('Dynamo installée : niveau '+G.dyn+' !')};sh.append(b)}
""")
open('template.html','w').write(t);print('ok26')
