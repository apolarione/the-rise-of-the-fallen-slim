t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# Garou HP state
rep("S={aff,p:G.tuto?1:0,r:0,room:0,poison:0,hp:100,max:100,","S={aff,p:G.tuto?1:0,r:0,room:0,poison:0,hp:100,max:100,gh:60,gm:60,")
rep("S.room=S.p?roomIdx(S.p,S.r):0;S.camp=0;coach()","S.room=S.p?roomIdx(S.p,S.r):0;S.camp=0;coach();if(S.gm==null){S.gm=60;S.gh=60}")
rep("const slimX=()=>LW/2-40,","const wolfUp=()=>G.garou&&S.gh>0,slimX=()=>LW/2-40,")
# damage only while standing
rep("const per=.35+(G.garou?.65:0)+","const per=.35+(wolfUp()?.65:0)+")
rep(" if(G.garou)hitFoe(GAROU,-1)"," if(wolfUp())hitFoe(GAROU,-1)")
# foe targets: allies 30%, Garou 30%, else Slim
rep("const alive=S.allies.filter(a=>a.hp>0),tgt=alive.length&&Math.random()<.3?alive[rnd(alive.length)]:null",
    "const alive=S.allies.filter(a=>a.hp>0),r0=Math.random(),tgt=alive.length&&r0<.3?alive[rnd(alive.length)]:null,wt=!tgt&&wolfUp()&&r0>=.3&&r0<.6")
rep("if(tgt){tgt.hp=Math.max(0,tgt.hp-foe.atk);",
    "if(wt){S.gh=Math.max(0,S.gh-foe.atk);view.wolfHurt=performance.now();float(garouX(),GY-70,'−'+foe.atk,'#ff6f8a',1);burst(...arenaPt(garouX(),GY-40),'#ff5b7b',8)}\n else if(tgt){tgt.hp=Math.max(0,tgt.hp-foe.atk);")
rep(" if(tgt&&tgt.hp<=0)await allyDown(tgt)"," if(tgt&&tgt.hp<=0)await allyDown(tgt)\n if(wt&&S.gh<=0)await wolfDown()")
rep("if(foe.ab==='poison'&&!tgt)","if(foe.ab==='poison'&&!tgt&&!wt)")
rep("async function allyDown(a){","""async function wolfDown(){
 await wait(250)
 if(G.elixir>0){G.elixir--;S.gh=Math.ceil(S.gm/2);view.wolfHurt=performance.now();float(garouX(),GY-80,'Élixir !','#7dffc6',1);tone(660,.2);tone(990,.3,'triangle',.1,.12);save();hud();return}
 tone(140,.5,'sawtooth',.07);buzz([40,40,80]);save();hud()
 await panel('Garou est à terre','Il se relèvera au prochain<br>'+img(FIRE_URL,18)+' <b>feu de camp</b>.<p>D’ici là, Slim se bat<br><b>sans ses dégâts ×3</b>…</p>',[['Continuer']],SP.flee_pic||wolfPic)
}
async function allyDown(a){""")
# healer heals Garou too
rep("S.allies.forEach(a=>{if(a.hp>0&&a.hp<a.max)a.hp=Math.min(a.max,a.hp+hs)});hud()}","S.allies.forEach(a=>{if(a.hp>0&&a.hp<a.max)a.hp=Math.min(a.max,a.hp+hs)});if(wolfUp())S.gh=Math.min(S.gm,S.gh+hs);hud()}")
# camp heals Garou
rep("S.camp=1;S.hp=S.max;S.poison=0;S.allies.forEach(a=>a.hp=a.max);","S.camp=1;S.hp=S.max;S.poison=0;S.gh=S.gm;S.allies.forEach(a=>a.hp=a.max);")
# arena drawing: blink when hurt, sleeping when down, HP pip
rep("""if(G.garou&&wolf.complete&&wolf.naturalWidth){const[fi,row]=wolfFrame(now),k=80/244
  c.drawImage(wolf,fi*WW,row*WH,WW,WH,Math.round(garouX()-WW*k/2),Math.round(GY+2-252*k),WW*k,WH*k)}""",
"""if(G.garou&&S.gh<=0&&SP.garou_sleep){const i=Math.floor(now/520)%4;c.globalAlpha=.85;c.drawImage(SP.garou_sleep,i*128,0,128,96,Math.round(garouX()-48),GY-66,96,72);c.globalAlpha=1}
 else if(G.garou&&wolf.complete&&wolf.naturalWidth){const[fi,row]=wolfFrame(now),k=80/244,bl=now-(view.wolfHurt||-1e4)<450&&Math.floor(now/60)%2
  c.globalAlpha=bl?.35:1;c.drawImage(wolf,fi*WW,row*WH,WW,WH,Math.round(garouX()-WW*k/2),Math.round(GY+2-252*k),WW*k,WH*k);c.globalAlpha=1}""")
rep("$('hp').innerHTML=life+' / '+S.max+' PV'+","$('hp').innerHTML=life+' / '+S.max+' PV'+(G.garou&&S.p&&!camp?'<br><span style=\"color:'+(S.gh>0?'#c9b8ff':'#ff6f8a')+'\">Garou '+(S.gh>0?S.gh+' / '+S.gm:'K.O.')+'</span>':'')+")
# team panel
rep("' <b>Garou</b> · dégâts ×3</p>'","' <b>Garou</b> · '+(S.gh>0?S.gh+' / '+S.gm+' PV · dégâts ×3':'à terre jusqu’au feu de camp')+'</p>'")
# join text
rep("Seul, Slim est presque inoffensif.<p>Avec Garou à ses côtés,<br><b>ses dégâts sont triplés</b>.</p>Et les monstres n’attaquent<br>jamais le loup.",
    "Seul, Slim est presque inoffensif.<p>Avec Garou à ses côtés,<br><b>ses dégâts sont triplés</b>.</p>Mais les monstres<br>le frappent aussi&nbsp;:<br>s’il tombe, il se relève<br>au prochain "+"'+img(FIRE_URL,16)+' <b>feu de camp</b>.")
open('template.html','w').write(t);print('ok14')
