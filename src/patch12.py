t=open('template.html').read()
def rep(a,b):
  global t;assert t.count(a)==1,a;t=t.replace(a,b)
rep("const per=1+.5*allyBonus(t);","const per=.35+(G.garou?.65:0)+.6*allyBonus(t);")
rep("const GAROU=2","const GAROU=1")
rep("Il veille désormais sur Slim : <b>+'+GAROU+' dégâts</b> à chaque coup, et les monstres ne l’attaquent jamais.","Seul, Slim est presque inoffensif.<p>Avec Garou à ses côtés,<br><b>ses dégâts sont triplés</b>.</p>Et les monstres n’attaquent<br>jamais le loup.")
rep("' <b>Garou</b> · +'+GAROU+' à chaque coup</p>'","' <b>Garou</b> · dégâts ×3</p>'")
rep("{name:'Garou',pic:wolfPic,s:1,anim:1,life:80,atk:9,","{name:'Garou',pic:wolfPic,s:1,anim:1,life:36,atk:8,")
open('template.html','w').write(t);print('ok12')
