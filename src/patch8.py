t=open('template.html').read()
def rep(a,b,n=1):
  global t
  assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
# ---- CSS
rep(".chance{","""@font-face{font-family:SlimSerif;src:url(data:font/ttf;base64,__FONT__) format('truetype')}
dialog{font:16px/1.3 SlimSerif,Georgia,serif}dialog h2{font:32px/1 SlimSerif,Georgia,serif;letter-spacing:0}dialog .body{font:16px/1.35 SlimSerif,Georgia,serif}dialog button{font:16px/1.2 SlimSerif,Georgia,serif}
dialog small,dialog .shop small,dialog .nest small,dialog .dx span,dialog .pick span,dialog .it{font-family:system-ui,sans-serif}
dialog p{margin:0 0 9px}
dialog.frame{background:none;border:24px solid transparent;border-image:var(--frame) 12 fill/24px stretch;border-radius:0;padding:4px 8px 8px;image-rendering:pixelated;box-shadow:none;filter:drop-shadow(0 12px 30px #000c)}
dialog.parch{background:none;border:24px solid transparent;border-image:var(--parch) 24 fill/24px stretch;border-radius:0;padding:4px 6px;color:#3b2413;image-rendering:pixelated;box-shadow:none;filter:drop-shadow(0 12px 30px #000c)}
dialog.parch h2{color:#7a2412}dialog.parch .body{color:#3b2413;text-align:left}dialog.parch b{color:#5a1608}dialog.parch [style*="color"]{filter:brightness(.5) saturate(1.6)}
dialog.parch button,dialog.parch button.primary{background:none;border:8px solid transparent;border-image:var(--button-wax) 8 fill/8px stretch;border-radius:0;color:#fff1d0;box-shadow:none;padding:5px;text-shadow:0 1px #4a1008;image-rendering:pixelated}dialog.parch button:active{border-image-source:var(--button-wax-pressed)}dialog.frame button.primary{background:none;border:8px solid transparent;border-image:var(--button-jade) 8 fill/8px stretch;border-radius:0;box-shadow:none;color:#0d2a2a;padding:5px;image-rendering:pixelated}dialog.frame button.primary:active{border-image-source:var(--button-jade-pressed)}.lvl{display:block;width:100%;max-width:320px;margin:0 auto 8px;image-rendering:pixelated}
dialog.parch .dx{background:#dcc08a;border-color:#a98250}dialog.parch .dx b{color:#3b2413}dialog.parch .dx span{color:#6a4a2a}dialog.parch .body img{filter:drop-shadow(0 1px #0004)}
.new{background:#7dffc6;color:#10283a!important;padding:0 5px;border-radius:4px}.note{margin-top:6px;color:#7dffc6}.choice{margin-top:6px;color:#ddd5f7}
#coach{position:absolute;left:5%;right:34%;bottom:6px;z-index:3;padding:0 2px;background:none;border:12px solid transparent;border-image:var(--parch) 24 fill/12px stretch;color:#3b2413;font:16px/1.3 SlimSerif,Georgia,serif;text-align:center;image-rendering:pixelated;filter:drop-shadow(0 6px 12px #000c);opacity:0;transform:translateY(-8px) scale(.96);transition:.25s;pointer-events:none}
#coach.show{opacity:1;transform:none;pointer-events:auto}#coach b{color:#1f5fa8}#coach:before{content:'';position:absolute;right:-9px;top:40%;border:9px solid transparent;border-left-color:#d9be86;border-right:0}
#banner{position:absolute;left:0;right:0;top:40%;text-align:center;font:32px/1 SlimSerif,Georgia,serif;color:#ffe9a0;text-shadow:0 2px 0 #3a1f0a,0 0 10px #000;opacity:0;pointer-events:none}
#banner.show{animation:banner 1.7s ease forwards}@keyframes banner{0%{opacity:0;transform:translateX(-24px)}15%,75%{opacity:1;transform:none}100%{opacity:0;transform:translateX(24px)}}
#arena.danger{animation:danger .9s infinite alternate}@keyframes danger{to{border-color:#ff3b5c;box-shadow:0 0 22px #ff3b5caa}}
.chance{""")
rep('<section id="arena"><canvas id="scene"></canvas>','<section id="arena"><canvas id="scene"></canvas><div id="banner"></div>')
rep('<div id="banner"></div>','<div id="banner"></div><div id="coach"></div>')
rep("#fx{position:fixed;inset:0;","#fx{position:fixed;inset:0;width:100%;height:100%;")
# ---- alphabet H
rep("G:'0f10101711110f',","G:'0f10101711110f',H:'1111111f111111',")
# ---- Garou as a monster
rep("const M=[","const wolfPic=document.createElement('canvas');wolfPic.width=84;wolfPic.height=86\nconst M=[")
rep(" {name:'Drake écarlate',"," {name:'Garou',pic:wolfPic,s:1,anim:1,life:130,atk:9,every:3,weak:1,power:2,ab:'resist'},\n {name:'Drake écarlate',")
rep("const AB={","const AB={resist:'Fourrure épaisse : seule la glace le blesse vraiment, le reste fait 4 fois moins de dégâts.',")
rep("function wolfFrame(now){const a=now-view.wolfAtk;","function wolfFrame(now,atk=view.wolfAtk){const a=now-atk;")
rep("function wolfThumb(){","""function wolfPortrait(){if(!wolf.naturalWidth)return;const g=wolfPic.getContext('2d');g.clearRect(0,0,84,86);g.save();g.translate(84,0);g.scale(-1,1);g.drawImage(wolf,0,0,WW,WH,0,0,84,85);g.restore();const m=M.find(m=>m.anim);m.url=wolfPic.toDataURL();m.dark=silhouette(wolfPic,'#06040f').toDataURL();m.white=silhouette(wolfPic,'#fff')}
wolf.addEventListener('load',wolfPortrait)
function wolfThumb(){""")
rep("const view={sc:0,","const view={foeAtk:-1e5,sc:0,")
# ---- arena drawing
rep("for(const[a,r]of[[garouX(),34],[X,18],[Y,26]]){","for(const[a,r]of[...(G.garou?[[garouX(),34]]:[]),[X,18],[Y,26]]){")
rep(" if(wolf.complete&&wolf.naturalWidth){const[fi,row]=wolfFrame(now),k=80/244"," if(G.garou&&wolf.complete&&wolf.naturalWidth){const[fi,row]=wolfFrame(now),k=80/244")
rep("  c.drawImage(m.pic,-w/2,-h,w,h);if(v>0){c.globalAlpha=view.a*v*.8;c.drawImage(m.white,-w/2,-h,w,h)}",
"""  if(m.anim&&wolf.naturalWidth){const[fi,row]=wolfFrame(now,view.foeAtk),kk=92/244,dw=WW*kk,dh=WH*kk;c.scale(-1,1);c.drawImage(wolf,fi*WW,row*WH,WW,WH,-dw/2,2-252*kk,dw,dh)
   if(v>0){c.globalAlpha=view.a*v*.6;c.globalCompositeOperation='lighter';c.drawImage(wolf,fi*WW,row*WH,WW,WH,-dw/2,2-252*kk,dw,dh)}}
  else if(m.sheet){const at=now-view.foeAtk,ht=now-view.hit;let row=0,i=Math.floor(now/150)%6
   if(ht>=0&&ht<200&&m.hitPic?.width){c.drawImage(m.hitPic,-w/2,-h,w,h)}else{if(at>=0&&at<570){row=1;i=Math.min(5,Math.floor(at/95))}c.drawImage(m.sheet,i*m.fw,row*m.fh,m.fw,m.fh,-w/2,-h,w,h)}}
  else{c.drawImage(m.pic,-w/2,-h,w,h);if(v>0){c.globalAlpha=view.a*v*.8;c.drawImage(m.white,-w/2,-h,w,h)}}""")
# ---- combat
rep("  if(foe.ab==='shield'&&elem!==foe.weak)dmg=Math.ceil(dmg/2)\n","""  if(foe.ab==='shield'&&elem!==foe.weak)dmg=Math.ceil(dmg/2)
  const tn=performance.now(),fyy=GY-foe.pic.height*foe.s-(foe.fly?14:0)-16
  if(foe.ab==='resist'&&elem>=0&&elem!==foe.weak){dmg=Math.max(1,Math.round(dmg/4));if(tn-lastRes>900){lastRes=tn;float(foeX()-22,fyy,'Résiste…','#b8b0d0')}if(!S.p)coach('Il <b>résiste</b> ! Seule la <b>glace</b> le blesse vraiment.',2)}
  if(elem===foe.weak&&tn-lastSE>900){lastSE=tn;if(SP.super_effective?.width)floaters.push({x:Math.min(LW-52,foeX()),y:fyy-2,img:SP.super_effective,t0:tn});else float(foeX(),fyy-10,'Super efficace !','#ffe35c',1);if(!S.p&&!S.coach[3])coach()}
""")
rep("  const[cx,cy]=foeCenter();burst(cx,cy,elem<0?'#ff6a4a':ELEM[elem].fx,6);hud()","  const[cx,cy]=foeCenter();burst(cx,cy,elem<0?'#ff6a4a':ELEM[elem].fx,6);hud()\n  if(elem>=0)spawnFx('hit_'+['fire','ice','thunder','plant'][elem],5,foeX()+(Math.random()-.5)*18,GY-foe.pic.height*foe.s/2-(foe.fly?14:0)+(Math.random()-.5)*14,34,320)\n  if(!S.p&&foe.hp>0&&foe.hp/foe.life<=.4)coach('Il faiblit ! Lance une <b>étoile</b> pour le capturer…<br>ou achève-le pour son or.',3)")
rep("function hitFoe(dmg,elem,from){","let lastRes=0,lastSE=0\nfunction hitFoe(dmg,elem,from){")
rep(" hitFoe(GAROU,-1)\n"," if(G.garou)hitFoe(GAROU,-1)\n")
rep(" await wait(150)\n await tween(view,{dx:-26},140,E.in)"," await wait(150);view.foeAtk=performance.now()\n await tween(view,{dx:-26},140,E.in)")
rep("   tone(sp===3?110:220,.25,'sawtooth',.05);buzz(20)","   tone(sp===3?110:220,.25,'sawtooth',.05);buzz(20);view.shake=performance.now()+(sp===3?320:180)")
rep("  if(combo>1)float(LW/2,52,'Combo ×'+combo,'#ffd970',1)","  if(combo>1)float(LW/2,52,'Combo ×'+combo,'#ffd970',1);if(combo>=3)view.shake=performance.now()+220")
rep("if(busy||G.stars<=0||foe.hp<=0)return","if(busy||!foe||G.stars<=0||foe.hp<=0)return")
rep(" // capture star"," drawArenaFx(c,now)\n // capture star")
rep("const y=f.y-E.out(u)*20,sz=f.big?16:12","const y=f.y-E.out(u)*20,sz=f.big?16:12;if(f.img){const iw=f.img.width,ih=f.img.height;c.drawImage(f.img,Math.round(f.x-iw/2),Math.round(y-ih/2),iw,ih);continue}")
rep("  const[bx2,by2]=arenaPt(foeX(),GY-8);burst(bx2,by2,'#ffd970',26,1.3);buzz([30,40,30])","  const[bx2,by2]=arenaPt(foeX(),GY-8);burst(bx2,by2,'#ffd970',26,1.3);buzz([30,40,30]);spawnFx('capture_flash',6,foeX(),GY-16,70,520)")
rep("function fillFresh(){","""function findMoveOf(t){for(let r=0;r<N;r++)for(let c=0;c<N;c++)for(const[dr,dc]of[[0,1],[1,0]]){const r2=r+dr,c2=c+dc;if(r2>=N||c2>=N||grid[r][c].web||grid[r2][c2].web)continue
 swapT([r,c],[r2,c2]);const ok=(grid[r][c].t===t&&matchAt(r,c))||(grid[r2][c2].t===t&&matchAt(r2,c2));swapT([r,c],[r2,c2]);if(ok)return[[r,c],[r2,c2]]}return null}
function fillFresh(){""")
rep("hintTimer=setTimeout(()=>{if(!busy){hintMove=findMove();","hintTimer=setTimeout(()=>{if(!busy&&!S.camp){hintMove=(foe&&findMoveOf(foe.weak))||findMove();")
# ---- camp board + input
rep("function drawBoard(now){\n const g=bx,","function drawBoard(now){\n if(S.camp===1){drawCamp(now);return}\n const g=bx,")
rep(" if(busy||!e.isPrimary)return;const p=cellFrom(e);if(!p)return"," if(S.camp===1){if(e.isPrimary&&!$('modal').open)campTap(e);return}\n if(busy||!e.isPrimary)return;const p=cellFrom(e);if(!p)return")
# ---- fx coins
rep("  let x,y,s=p.size,a=1\n","  if(p.k==='coin'){if(now<p.t0)continue;if(stepCoin(p,now))parts.splice(i,1);continue}\n  if(p.k==='img'){const fw=p.img.width/p.frames,fr=p.fr??Math.min(p.frames-1,Math.floor(u*p.frames)),tt=(now-p.t0)/1000,px=p.vx!=null?p.x+p.vx*tt:p.x,py=p.vy!=null?p.y+p.vy*tt+300*tt*tt:p.y,sz=p.size||16;fxx.globalCompositeOperation='source-over';fxx.globalAlpha=p.vx!=null?1-u*u:1;fxx.imageSmoothingEnabled=false;fxx.drawImage(p.img,fr*fw,0,fw,p.img.height,px-sz/2,py-sz/2,sz,sz*p.img.height/fw);fxx.globalAlpha=1;fxx.globalCompositeOperation='lighter';continue}\n  let x,y,s=p.size,a=1\n")
rep("for(let i=parts.length;i--;){const p=parts[i],u=(now-p.t0)/p.dur;if(u<0)continue;if(u>=1){parts.splice(i,1);continue}","for(let i=parts.length;i--;){const p=parts[i],u=(now-p.t0)/p.dur;if(p.k!=='coin'){if(u<0)continue;if(u>=1){parts.splice(i,1);continue}}")
# ---- save defaults + migration
rep("let G={gold:10,","let G={tuto:0,garou:0,gold:10,")
rep("if(v)G={...G,...v}}catch(e){}","if(v){if(v.started&&v.tuto==null){v.tuto=1;v.garou=1}G={...G,...v}}}catch(e){}")
# ---- textures (after atelier is defined)
rep("/* ---------- tower of paliers ---------- */","""/* ---------- window textures ---------- */
;(()=>{
 const c=document.createElement('canvas'),{block,gem}=atelier(c,48,48)
 block(0,0,48,48,'#130f25');[0,8,9,7,0,4,5,3,1,0].forEach((col,i)=>{block(i,i,48-2*i,1,col);block(i,47-i,48-2*i,1,col);block(i,i,1,48-2*i,col);block(47-i,i,1,48-2*i,col)})
 block(10,10,28,28,'#130f25');for(const[x,y]of[[5,5],[42,5],[5,42],[42,42]])gem(x,y,4)
 const W=96,H=120,p=document.createElement('canvas');p.width=W;p.height=H;const g=p.getContext('2d'),d=g.createImageData(W,H);let s=7
 const r=()=>(s=s*16807%2147483647)/2147483647
 const tear=[...Array(W+H)].map(()=>1+Math.floor(r()*3))
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4,e=Math.min(x,y,W-1-x,H-1-y),t=e===x?tear[y]:e===W-1-x?tear[H-1-y]:e===y?tear[H+x]:tear[H+W-1-x]
  if(e<t){d.data[i+3]=0;continue}
  const n=(r()-.5)*14+Math.sin(x*.21+y*.05)*5+Math.sin(y*.17)*4,dk=Math.max(0,9-e)*7+(r()<.004?40:0)
  d.data[i]=236+n-dk;d.data[i+1]=214+n-dk*1.15;d.data[i+2]=166+n-dk*1.4;d.data[i+3]=255}
 g.putImageData(d,0,0)
 document.documentElement.style.setProperty('--frame','url('+c.toDataURL()+')');document.documentElement.style.setProperty('--parch','url('+p.toDataURL()+')')
})()

/* ---------- tower of paliers ---------- */""")
open('template.html','w').write(t)
print('ok8')
