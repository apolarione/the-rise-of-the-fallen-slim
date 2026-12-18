t=open('template.html').read()
def rep(a,b):
  global t;assert t.count(a)==1,a;t=t.replace(a,b)
rep("const count=[0,0,0,0,0];const mult=1+.25*(combo-1)","const count=[0,0,0,0,0];const mult=.6**(combo-1)")
rep("for(let t=0;t<4;t++)if(count[t]){const per=2+allyBonus(t);hitFoe(Math.round(count[t]*per*(foe.weak===t?2:1)*(S.aff===t?1.5:1)*mult),t)}",
    "for(let t=0;t<4;t++)if(count[t]){const per=1+.5*allyBonus(t);hitFoe(Math.max(1,Math.round(count[t]*per*(foe.weak===t?2:1)*(S.aff===t?1.5:1)*mult)),t)}")
rep("const GAROU=3","const GAROU=2")
rep("{name:'Garou',pic:wolfPic,s:1,anim:1,life:130,","{name:'Garou',pic:wolfPic,s:1,anim:1,life:80,")
rep("const scaleOf=p=>({life:1+.35*(p-1),atk:1+.18*(p-1)})","const scaleOf=p=>({life:1+.3*(p-1),atk:1+.22*(p-1)})")
open('template.html','w').write(t);print('ok11')
t=open('template.html').read()
a="if(foe.ab==='regen'&&foe.hp<foe.life){foe.hp=Math.min(foe.life,foe.hp+4);float(foeX(),GY-62,'+4','#7dffc6',1)"
assert t.count(a)==1
t=t.replace(a,"if(foe.ab==='regen'&&foe.hp<foe.life){foe.hp=Math.min(foe.life,foe.hp+2);float(foeX(),GY-62,'+2','#7dffc6',1)")
t=t.replace("regen:'Spores : regagne 4 PV","regen:'Spores : regagne 2 PV");open('template.html','w').write(t);print('ok11b')
