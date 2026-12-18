t=open('template.html').read()
def rep(a,b):
  global t;assert t.count(a)==1,a[:80];t=t.replace(a,b)
rep("if(!S.p)coach('Il <b>résiste</b> ! Seule la <b>glace</b> le blesse vraiment.',2)","")
rep("if(!S.p&&foe.hp>0&&foe.hp/foe.life<=.4)coach('Il faiblit ! Lance une <b>étoile</b> pour le capturer…<br>ou achève-le pour son or.',3)",
    "if(S.p&&foe.hp>0&&foe.hp/foe.life<=.4&&G.stars>0)tip('capture','Il faiblit ! Touche <b>Capturer</b> pour lancer une <b>étoile</b>. Plus il est faible, plus ça marche.')")
rep("foe.hp=Math.max(0,foe.hp-dmg);","foe.hp=Math.max(S.p?0:Math.ceil(foe.life*.15),foe.hp-dmg);")
rep(" hud()\n if(foe.hp<=0)return knockout()\n const hs"," hud()\n if(!S.p&&foe.hp<=Math.ceil(foe.life*.15))return tutoChoice()\n if(foe.hp<=0)return knockout()\n const hs")
rep(" save();busy=false;hud();armHint()\n}\nasync function foeAttack",""" save();busy=false;hud();armHint()
 if(!S.p&&tick){S.tm=(S.tm||0)+1;if(S.tm===2){coach('Le loup <b>résiste</b> à presque tout…<br>Sa faiblesse : la <b>glace</b> ! Aligne des runes de glace.',1);hintMove=findMoveOf(1)||findMove();hintAt=performance.now()}}
 if(S.p&&tick)tip('weak','Chaque monstre a une <b>faiblesse</b>, écrite sous l’arène. Vise-la : dégâts ×2 !')||(G.potion>0&&S.hp<S.max*.5&&tip('potion','PV bas ! Touche la <b>potion</b> sous ta barre de vie : +40 '+img(HEART_URL,13)+' PV.'))
}
async function foeAttack""")
rep(" if(busy||!foe||G.stars<=0||foe.hp<=0)return\n busy=true;sel=null;hintMove=null;G.stars--;hud()"," if(busy||!foe||G.stars<=0||foe.hp<=0)return\n if(!S.p){coach('Pas encore ! Affaiblis-le d’abord…');return}\n busy=true;sel=null;hintMove=null;G.stars--;hud()")
rep("let G={tuto:0,","let G={learn:{},skip:0,tuto:0,")
rep("#arena{position:relative;","#coach a.skip{display:block;margin-top:4px;font-size:12px;color:#8a6a48;text-decoration:underline;cursor:pointer}dialog.title button.skipt{display:block;margin:12px auto 0;background:none;border:0;box-shadow:none;color:#b8a8e0;font:15px SlimSerif,Georgia,serif;text-decoration:underline;padding:6px;animation:logoIn .6s 1s both}\n#arena{position:relative;")
open('template.html','w').write(t);print('ok13')
t=open('template.html').read()
a="  for(const k of make.keys())clear.delete(k)\n"
assert t.count(a)==1
t=t.replace(a,"  for(const k of[...make.keys()]){if(done.has(k))make.delete(k);else clear.delete(k)}\n")
a="  const runs=findRuns();if(!runs.length)break\n  combo++\n"
assert t.count(a)==1
t=t.replace(a,"  const runs=findRuns();if(!runs.length)break\n  if(combo>=14){await reshuffle();break}\n  combo++\n")
open('template.html','w').write(t);print('ok13b')
t=open('template.html').read()
t=t.replace("#arena{position:relative;",".dx span{white-space:nowrap;letter-spacing:-.2px}\n#arena{position:relative;",1)
open('template.html','w').write(t);print('ok13c')
