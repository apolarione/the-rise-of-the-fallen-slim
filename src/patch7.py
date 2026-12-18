t=open('template_v7.html').read()
def rep(a,b,n=1):
  global t
  assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
def cut(start,end,new):
  global t
  i=t.index(start);j=t.index(end);t=t[:i]+new+t[j:]
cut('/* ---------- tower ---------- */','/* ---------- turn logic ---------- */',open('p7/a.js').read())
cut('/* ---------- rooms ---------- */','/* ---------- input ---------- */',open('p7/b.js').read()+open('p7/camp.js').read())
i=t.index('/* ---------- save / restore ---------- */');t=t[:i]+open('p7/spr.js').read()+open('p7/c.js').read()
t=t.replace('S.stars','G.stars')
# sprites & items & save
rep("const RUNES=[","""const coin=sprite('..1111../.122221./12233221/12322221/12322221/12222221/.122221./..1111..',['','#8a4a10','#ffc43a','#fff6b0'])
const torchS=sprite('...3.../..343../.34543./.34443./..444../.11111./..121../..121../..121../..121../..121../..111..',['','#3a1f0a','#9a5d2a','#ff6a1a','#ffb43a','#fff3a0'])
const potionS=sprite('..111../..121../..111../.13441./1344441/1444441/1444441/.14441./..111..',['','#2a1030','#c9a070','#ffd0dc','#ff4f6f'])
const elixirS=sprite('...5.../..111../..121../..111../.13441./1344441/1444441/1444441/.14441./..111..',['','#10302a','#c9a070','#e9fff4','#3fe0a8','#fff6b0'])
const eggS=sprite('..111../.12221./1222321/1222221/1232221/1222221/.12221./..111..',['','#4a3a40','#f4ecd8','#b8a98a'])
const rareS=sprite('..111../.12221./1222321/1232221/1222231/1322221/.12231./..111..',['','#3a1a55','#ffe9a0','#b46cff'])
let COIN_URL=outline(coin,'#3a2205').toDataURL()
const ITEMS={torch:{name:'Torche',short:'torches',desc:'Allume un feu de camp',pic:torchS},potion:{name:'Potion',short:'potions',desc:'+40 PV à Slim, en combat',pic:potionS},elixir:{name:'Élixir de vie',short:'élixirs',desc:'Sauve un monstre de la mort',pic:elixirS},stars:{name:'Étoile',short:'étoiles',desc:'Pour capturer',pic:null},egg:{name:'Œuf commun',short:'œufs',desc:'Éclot en 1 h au-dessus du feu',pic:eggS},rare:{name:'Œuf rare',short:'œufs rares',desc:'Éclot en 3 h · monstre puissant',pic:rareS}}
const RUNES=[""")
rep("const ICON_URL=ICONS.map(c=>c.toDataURL())","const ICON_URL=ICONS.map(c=>c.toDataURL())\nITEMS.stars.pic=star;for(const k in ITEMS)ITEMS[k].url=outline(ITEMS[k].pic,'#1a0f22').toDataURL()")
rep("function saveInv(){","""let G={gold:10,stars:4,torch:2,potion:1,elixir:0,egg:0,rare:0,incub:[],stranded:[],best:0,started:0,run:null}
try{const v=JSON.parse(localStorage.getItem('slimland-save'));if(v)G={...G,...v}}catch(e){}
function save(){G.run=S&&S.p&&!S.dead&&S.camp!==2?{...S}:null;try{localStorage.setItem('slimland-save',JSON.stringify(G))}catch(e){}}
function saveInv(){""")
rep("ab:'fade'}","ab:'fade',role:'healer'}")
rep("ab:'greedy'}","ab:'greedy',role:'bag'}")
rep("curse:'Malédiction : chaque attaque change jusqu’à 3 cœurs du plateau en runes.'","curse:'Malédiction : chaque attaque change jusqu’à 3 runes de ton élément en d’autres runes.'")
rep("const floorOf=i=>Math.floor(i/3),roomOf=m=>ROOMS.filter(r=>r.pool.includes(m.name)).map(r=>r.name).join(' · ')\n","")
rep("FLOORS[floorOf(k)].fx","FLOORS[Math.floor(k/3)].fx")
rep("do t=rnd(5);","do t=rnd(4);")
rep("const o=cell(rnd(5));","const o=cell(rnd(4));")
rep("  if(count[4])healSlim(Math.round(count[4]*(3+allyBonus(4))*mult))\n","")
rep("""function healSlim(n){
 pending.push(wait(480).then(()=>{S.hp=Math.min(S.max,S.hp+n);float(slimX(),GY-48,'+'+n,'#7dffc6',1);tone(700,.15);hud()}))
}
""","")
rep("flyer(p,o.t===4?slimCenter():foeCenter(),","flyer(p,foeCenter(),")
# end turn: healers + save
rep(""" if(foe.hp<=0)return knockout()
 if(tick&&S.poison>0)""",""" if(foe.hp<=0)return knockout()
 const hs=tick?healers():0
 if(hs){const n=Math.min(2*hs,S.max-S.hp);if(n>0){S.hp+=n;float(slimX()-14,GY-56,'+'+n,'#7dffc6')}S.allies.forEach(a=>{if(a.hp>0&&a.hp<a.max)a.hp=Math.min(a.max,a.hp+hs)});hud()}
 if(tick&&S.poison>0)""")
rep(""" if(!findMove())await reshuffle()
 busy=false;hud();armHint()""",""" if(!findMove())await reshuffle()
 save();busy=false;hud();armHint()""")
# foe attack: target slim or an ally
rep(""" S.hp=Math.max(0,S.hp-foe.atk);view.slimHurt=view.shake=performance.now();view.shake+=280
 float(slimX(),GY-48,'−'+foe.atk,'#ff6f8a',1);tone(90,.3,'square',.08);buzz(60)
 const[x,y]=slimCenter();burst(x,y,'#ff5b7b',10);hud()
 await tween(view,{dx:0},220,E.out)""",""" const alive=S.allies.filter(a=>a.hp>0),tgt=alive.length&&Math.random()<.3?alive[rnd(alive.length)]:null
 view.shake=performance.now()+280;tone(90,.3,'square',.08);buzz(60)
 if(tgt){tgt.hp=Math.max(0,tgt.hp-foe.atk);tgt.hit=performance.now();const[ax,ay]=allyPos(tgt);float(ax,ay-6,'−'+foe.atk,'#ff6f8a',1);burst(...arenaPt(ax,ay+8),'#ff5b7b',8)}
 else{S.hp=Math.max(0,S.hp-foe.atk);view.slimHurt=performance.now();float(slimX(),GY-48,'−'+foe.atk,'#ff6f8a',1);burst(...slimCenter(),'#ff5b7b',10)}
 hud()
 await tween(view,{dx:0},220,E.out)
 if(tgt&&tgt.hp<=0)await allyDown(tgt)""")
rep("if(foe.ab==='poison'){S.poison=3;","if(foe.ab==='poison'&&!tgt){S.poison=3;")
rep("const hs=grid.flat().filter(o=>o.t===4&&!o.sp)","const hs=grid.flat().filter(o=>o.t===S.aff&&!o.sp)")
rep("hs.forEach(o=>o.t=rnd(4))","hs.forEach(o=>o.t=(S.aff+1+rnd(3))%4)")
# arena: allies with HP + campfire
rep(""" S.allies.slice(-4).forEach((a,i,arr)=>{const h=Math.min(30,a.pic.height*2),w=a.pic.width*h/a.pic.height,x=Math.max(w/2+2,garouX()-24+i*17)
  c.globalAlpha=.9;c.drawImage(a.pic,x-w/2,GY-h-7+Math.round(Math.sin(now/180+i)*1.5),w,h);c.globalAlpha=1})""",""" const shown=S.allies.slice(-4)
 shown.forEach((a,i)=>{const p=picOf(a.name),[x,y,w,h]=allyBox(a,i),bl=now-(a.hit||-1e4)<450&&Math.floor(now/60)%2
  drawMon(c,a.name,x,y+h+Math.round(Math.sin(now/180+i)*1.5),h,now,true,bl?.3:.95)})""")
rep(""" // monster
 if(foe&&view.a>0){""",""" // ally HP pips
 shown.forEach((a,i)=>{const[x,y]=allyBox(a,i),f=a.hp/a.max;c.fillStyle='#0b0818';c.fillRect(Math.round(x-8),Math.round(y-4),16,3);c.fillStyle=f>.5?'#5ff0b8':f>.25?'#ffd24a':'#ff5b7b';c.fillRect(Math.round(x-7),Math.round(y-3),Math.max(1,Math.round(14*f)),1)})
 if(S.camp)campArt(c,foeX()-6,now)
 // monster
 if(foe&&view.a>0){""")
rep("function drawBoard(now){","""function allyBox(a,i){const p=picOf(a.name),h=Math.min(34,p.height*2),w=p.width*h/p.height;return[Math.max(w/2+2,garouX()-24+i*17),GY-h-7,w,h]}
function allyPos(a){const i=S.allies.slice(-4).indexOf(a);if(i<0)return[garouX(),GY-70];const[x,y]=allyBox(a,i);return[x,y]}
function campArt(c,x,now){
 drawFire(c,x,GY+2,.8,now);drawIncubator(c,x,GY+4,.8,now)
}
function drawBoard(now){""")
# CSS
rep("#stars{color:var(--gold);font-weight:800;font-size:17px}#stars canvas{width:20px;image-rendering:pixelated}","#stars{color:var(--gold);font-weight:800;font-size:15px;gap:4px}#stars canvas{width:18px;image-rendering:pixelated}#stars canvas.coin{width:13px;margin-left:4px}@media(max-width:380px){#logo{display:none}#stars{font-size:14px;padding:0 7px}}")
rep(".chance{",""".loot{margin-top:10px;padding:8px;border-radius:10px;background:#151229;border:1px solid #3a3160;font-size:13.5px}
dialog button:disabled{opacity:.45;cursor:default}
.camp h3,dialog>h3{margin:12px 0 2px;color:#ffd970;font-size:15px}.say{color:#aaa0cf;font-style:italic;font-size:12.5px}.purse{margin-top:8px;font-size:13px;color:#ffe9a0}
.shop button{display:flex;align-items:center;gap:9px;text-align:left;padding:8px 10px;margin-top:6px;font-size:14px}.shop span{display:flex;flex-direction:column;line-height:1.2}.shop small{color:#aaa0cf;font-weight:500;font-size:11.5px}.shop .pr{margin-left:auto;font-style:normal;color:#ffd970;white-space:nowrap;font-weight:800}.shop .pr small{margin-left:3px}
.nest{display:grid;grid-template-columns:1fr 1fr;gap:8px}.nest button{margin-top:4px;display:flex;flex-direction:column;align-items:center;gap:2px;padding:9px 4px;font-size:13px;background:radial-gradient(ellipse at 50% 100%,#ff8a3d33,transparent 70%),var(--panel)}.nest small{font-size:11px;color:#c9bff0;font-weight:600}.nest button.ready{border-color:#7dffc6;animation:glow 1s infinite alternate}@keyframes glow{to{box-shadow:0 0 14px #7dffc6aa}}
.items{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:10px 0 4px;text-align:left}.it{display:flex;gap:7px;align-items:center;background:#151229;border:1px solid #3a3160;border-radius:10px;padding:6px 8px;font-size:12.5px;font-weight:500}.it.none{opacity:.45}.it.wide{grid-column:1/-1}
.chance{""")
rep("monte une tour lunaire de salle en salle (RDC, sous-sol, étage) aux décors peints,","monte une tour lunaire palier après palier (monstres plus forts, plus de butin), allume des feux de camp avec des torches pour se soigner, acheter aux marchands et couver des œufs en temps réel, recrute un soigneur et un sac à butin, risque la mort définitive de ses monstres, aux décors peints,")
open('template.html','w').write(t)
print('ok')
