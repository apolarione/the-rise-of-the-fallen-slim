# Patch 29: scene readability after the step 3 review (BIBLE-SF.md § 0.6 sexies).
import re
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)

# ---------- Pod always readable: Cerbère stands clear on his left, units on a far row
rep("slimX=()=>wolfUp()?76:49,garouX=()=>26,","slimX=()=>wolfUp()?90:49,garouX=()=>31,")
rep("function allyBox(a,i){return[104+15*i,GY-40,32,32]}","function allyBox(a,i){return wolfUp()?[125+10*i,GY-38,24,24]:[92+14*i,GY-42,28,28]}")
rep("const pip=(x,y,f)=>{c.fillStyle='#2d2623';c.fillRect(Math.round(x)-8,Math.round(y),16,4);","const pip=(x,y,f,n=16)=>{c.fillStyle='#2d2623';c.fillRect(Math.round(x)-n/2,Math.round(y),n,4);")
rep("c.fillRect(Math.round(x)-7,Math.round(y)+1,Math.max(1,Math.round(14*f)),2)}","c.fillRect(Math.round(x)-n/2+1,Math.round(y)+1,Math.max(1,Math.round((n-2)*f)),2)}")
rep("pip(x,y-4,a.hp/a.max)}","pip(x,y-4,a.hp/a.max,wolfUp()?8:12)}")

# ---------- one text at a time: the scan clears the room title and owns the top left
rep("view.robotAct=5;view.slimAtk=view.scan=performance.now()","view.ban=null;view.robotAct=5;view.slimAtk=view.scan=performance.now()")
rep("if(f.known&&now-(view.scan||-1e5)<4500){txt('PV '+Math.max(0,f.hp)+'/'+f.life,140,54,'#fff4de',9,1,ink);txt('ATTAQUE '+f.atk,140,65,'#ff9a3c',9,1,ink)}}",
"if(f.known&&!foeTurn&&!view.ban&&now-(view.scan||-1e5)<5500){[['FAIBLESSE '+ELEM[f.weak].name.toUpperCase(),ELEM[f.weak].fx],['PV '+Math.max(0,f.hp)+'/'+f.life,'#fff4de'],['ATTAQUE '+f.atk,'#ff9a3c']].forEach(([s,k],i)=>txt(s,6,43+11*i,k,9,0,ink))}}")
rep("if(view.ban&&now-view.ban.t0<1700){","if(view.ban&&now-view.ban.t0>=1700)view.ban=null\n if(view.ban){")
rep(" float(Math.min(foeX(),LW-74),GY-24,'Faiblesse : '+ELEM[foe.weak].name,ELEM[foe.weak].fx,1)\n",'')
# a shot replaces the scan result
rep("view.shotCol=ELEM[e].fx;if(!charged)","view.scan=-1e5;view.shotCol=ELEM[e].fx;if(!charged)")

# ---------- leftovers of the dark theme in the light dialogs
i=t.index('/* light metal dialogs */');j=t.index('dialog.title{background:none',i)
t=t[:j]+"""dialog .choice,dialog .note,dialog .plan,dialog .num{color:#2d2623}dialog .plan .space,dialog .plan .space *{color:#fff4de}
dialog h2,dialog.parch h2{line-height:1.6;padding-top:6px}
dialog b,dialog.parch b,dialog .shop button b,dialog .nest button b{color:#03485a}dialog .shop .pr{color:#7a3813}
dialog [style*="color"],dialog.parch [style*="color"]{filter:brightness(.33) saturate(1.7)}dialog button:not(.primary) b[style*="color"]{filter:none}
"""+t[j:]
# the name tag already shows it
rep("float(foeX(),GY+16,guard?'Gardien !'","if(!isCube(foe)||guard)float(foeX(),GY-4,guard?'Gardien !'")
open('template.html','w').write(t);print('ok29')
