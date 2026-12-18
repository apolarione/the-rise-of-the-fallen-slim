t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,a;t=t.replace(a,b)
rep("const m=M.find(m=>m.anim);m.url=wolfPic.toDataURL()","const m=M.find(m=>m.anim);if(m.sheet)return;m.url=wolfPic.toDataURL()")
rep("if(m.anim&&wolf.naturalWidth){const[fi,row]=wolfFrame(now,view.foeAtk)","if(m.anim&&!m.sheet&&wolf.naturalWidth){const[fi,row]=wolfFrame(now,view.foeAtk)")
rep(" drawArenaFx(c,now)\n // capture star"," if(view.flee&&SP.garou_flee){const u=now-view.flee;if(u<2400){const fx=Y-10+u*u*.00009+u*.06,hop=Math.abs(Math.sin(u/75))*6;c.drawImage(SP.garou_flee,fx-48,GY-90-hop,96,96)}else view.flee=0}\n drawArenaFx(c,now)\n // capture star")
rep("c.save();c.translate(x,y);c.rotate(u*14);c.drawImage(star,-9,-8,18,16);c.restore()}","c.save();c.translate(x,y);c.rotate(u*14);const sf=starAt(now);if(sf)c.drawImage(...sf,-11,-11,22,22);else c.drawImage(star,-9,-8,18,16);c.restore()}")
rep("  c.drawImage(star,-11,-16,22,20);c.restore()}","  {const sf=starAt(now);if(sf)c.drawImage(...sf,-13,-19,26,26);else c.drawImage(star,-11,-16,22,20)}c.restore()}")
# coach bubble
rep("#coach{position:absolute;left:5%;right:34%;bottom:6px;z-index:3;padding:0 2px;background:none;border:12px solid transparent;border-image:var(--parch) 24 fill/12px stretch;",
    "#coach{position:absolute;left:3%;right:38%;top:44px;z-index:3;padding:0 4px;background:none;border:12px solid transparent;border-width:12px 12px 12px 27px;border-image:var(--coach) 8 8 8 18 fill/12px 12px 12px 27px stretch;")
rep("#coach:before{content:'';position:absolute;right:-9px;top:40%;border:9px solid transparent;border-left-color:#d9be86;border-right:0}","")
rep("dialog.parch h2{","dialog.parch.tall{border:0;border-image:none;background:var(--parch-tall) center/100% 100% no-repeat;padding:26px 22px 22px}canvas.hatch{width:96px;height:96px;image-rendering:pixelated;display:block;margin:0 auto}\n#logo{height:40px;width:auto;margin:-6px -2px;image-rendering:auto;filter:drop-shadow(0 2px 3px #000a)}\ndialog.title{background:none;border:0;box-shadow:none;width:min(96vw,460px);padding:0 8px 8px;text-align:center}dialog.title::backdrop{background:radial-gradient(#1a1233ee,#05030cf8)}\ndialog.title img.logo{width:100%;image-rendering:pixelated;display:block;margin:0 auto 6px;animation:logoIn .9s cubic-bezier(.2,1.4,.4,1) both,logoBob 4s 1s ease-in-out infinite}\n@keyframes logoIn{from{opacity:0;transform:scale(.6) translateY(-30px)}}@keyframes logoBob{50%{transform:translateY(-5px)}}\ndialog.title .body{color:#e8dcff;font:16px/1.4 SlimSerif,Georgia,serif;text-shadow:0 2px #000;margin:0 10px 14px;animation:logoIn .6s .5s both}dialog.title .body b{color:#7fd8ff}\ndialog.title button.primary{background:none;border:8px solid transparent;border-image:var(--button-wax) 8 fill/8px stretch;border-radius:0;color:#fff1d0;box-shadow:none;padding:6px;font:18px SlimSerif,Georgia,serif;text-shadow:0 1px #4a1008;image-rendering:pixelated;width:70%;display:block;margin:14px auto 0;animation:logoIn .6s .8s both}dialog.title button.primary:active{border-image-source:var(--button-wax-pressed)}\ndialog.parch h2{")
rep('<canvas id="logo" width="97" height="14" aria-label="Slimland"></canvas>','')
i=t.index("const logo=$('logo').getContext('2d')");j=t.index("return x+rows[0].length*2+2},0)",i)+len("return x+rows[0].length*2+2},0)")
t=t[:i]+t[j:]
rep("<title>Slimland • Le donjon lunaire</title>","<title>The Rise of the Fallen Slim</title>")
open('template.html','w').write(t);print('ok9')
t=open('template.html').read()
a="function allyBox(a,i){const p=picOf(a.name),h=Math.min(34,p.height*2),w=p.width*h/p.height;return[Math.max(w/2+2,garouX()-24+i*17),GY-h-7,w,h]}"
assert t.count(a)==1
t=t.replace(a,"function allyBox(a,i){const m=a.name==='Braise'?null:byName(a.name),p=picOf(a.name),h=m&&m.sheet?m.fh*m.s:Math.min(34,p.height*2),w=(m&&m.sheet?m.fw:p.width)*h/(m&&m.sheet?m.fh:p.height),n=Math.min(4,S.allies.length),sp=n>1?Math.max(14,(slimX()-28)/(n-1)):0;return[Math.round(16+i*sp),GY-h-5,w,h]}")
a="c.fillRect(Math.round(x-8),Math.round(y-4),16,3);"
assert t.count(a)==1
t=t.replace("shown.forEach((a,i)=>{const[x,y]=allyBox(a,i),f=a.hp/a.max;","shown.forEach((a,i)=>{const[x,y0,w,h]=allyBox(a,i),y=y0+h*.14,f=a.hp/a.max;")
open('template.html','w').write(t);print('ok9b')
t=open('template.html').read()
g=""" // Garou, the big werewolf companion
 if(G.garou&&wolf.complete&&wolf.naturalWidth){const[fi,row]=wolfFrame(now),k=80/244
  c.drawImage(wolf,fi*WW,row*WH,WW,WH,Math.round(garouX()-WW*k/2),Math.round(GY+2-252*k),WW*k,WH*k)}
"""
assert t.count(g)==1;t=t.replace(g,'')
a=" // back row: captured allies (further away)\n";assert t.count(a)==1;t=t.replace(a,g+a)
t=t.replace("return[Math.round(16+i*sp),GY-h-5,w,h]}","return[Math.round(Math.max(w*.36,16+i*sp)),GY-h-3,w,h]}")
t=t.replace(" if(S.camp)campArt(c,foeX()-6,now)"," if(S.camp)campArt(c,LW/2+22,now)")
t=t.replace('<span class="num" id="hp"></span></div>','<span class="num" id="hp"></span></div><button id="quaff" hidden></button>',1)
t=t.replace("#arena{position:relative;","#quaff{position:absolute;right:8px;top:62px;z-index:9;pointer-events:auto;display:flex;align-items:center;gap:2px;padding:2px 8px 2px 3px;border-radius:12px;background:#0b0818d0;border:1.5px solid #7dffc6;color:#7dffc6;font:700 13px ui-monospace,Menlo,monospace;box-shadow:0 0 10px #7dffc655}#quaff[hidden]{display:none}#quaff img{width:20px;image-rendering:pixelated}#quaff:disabled{opacity:.45;box-shadow:none}#quaff:active{transform:scale(.92)}\n#arena{position:relative;",1)
open('template.html','w').write(t);print('ok9c')
