t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
# Coffre vorace: make the star theft visible and explain it
rep("if(foe.ab==='greedy'&&G.stars>0){G.stars--;bumpStars();float(slimX(),GY-80,'−★','#ffd970',1);tone(300,.2,'square',.05)}",
"""if(foe.ab==='greedy'&&G.stars>0){G.stars--;bumpStars();hud();flyer(starTarget(),arenaPt(foeX(),GY-30),'#ffd970',0,700,7);tone(300,.2,'square',.05)
  await wait(700);float(foeX(),GY-40,'Vol d’étoile !','#ffd970',1);view.hit=performance.now();tone(200,.25,'square',.05);await wait(500)
  coach('Le <b>Coffre vorace</b> t’a volé<br>une '+img(starIcon.toDataURL(),15)+' <b>étoile</b>&nbsp;!<p>À chacune de ses attaques,<br>il en vole une.<br>Bats-le vite&nbsp;!</p>','thief')}""")
open('template.html','w').write(t);print('ok18')
