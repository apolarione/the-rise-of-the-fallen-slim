# Every cube carries a module, among six, one of them new: the unstable orb (BIBLE-SF.md § 0.6 quindecies C).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("for(const m of M)if(isCube(m)){m.fly=1;if(m.name!=='Cerbère'&&m.name!=='Drake-X')m.ab='none'}","for(const m of M)if(isCube(m)){m.fly=1;if(m.name!=='Cerbère')m.ab='none'}")
rep("/* ---------- turn logic ---------- */\n","""/* ---------- modules ---------- */
// ab: the ability of the former enemies that does the same thing
const MODS={
 filet:{n:'Filet',ab:'web',d:'Chaque coup reçu bloque 2 orbes.'},
 bouclier:{n:'Bouclier',ab:'shield',d:'Dégâts divisés par 2 hors faiblesse.'},
 surchauffe:{n:'Surchauffe',ab:'rage',d:'Attaque +3 après chaque coup reçu.'},
 spores:{n:'Spores',ab:'regen',d:'Regagne 2 PV après chaque échange.'},
 siphon:{n:'Siphon',ab:'drain',d:'Regagne la moitié des dégâts infligés.'},
 'orbe-instable':{n:'Orbe instable',d:'Détruis-le avant 0, ou Pod perd 8 PV.'}}
const UNS='orbe-instable',UN={N:4,DMG:8,WAIT:2}
const mod=k=>!!foe?.mods?.includes(k),abIs=a=>foe.ab===a||!!foe.mods?.some(k=>MODS[k].ab===a)
// modules of the room, drawn once and kept in the save; never one of the fight before
function pickMods(m,guard){
 const at=S.p+'.'+S.r;if(S.mod?.at===at)return S.mod.m
 const old=S.mod?.m||[],free=Object.keys(MODS).filter(k=>!old.includes(k)).sort(()=>Math.random()-.5)
 const l=!S.p||!isCube(m)?[]:S.p===1?[[],['filet'],[UNS]][S.r]:free.slice(0,guard&&S.p>=4?2:1)
 S.mod={at,m:l};return l}
const unCell=()=>grid.flat().find(o=>o?.un)
function unBorn(){const l=grid.flat().filter(o=>o&&!o.sp&&!o.web),o=l[rnd(l.length)];if(!o)return;o.un=UN.N;foe.unw=0;o.sc=.6;tween(o,{sc:1},260,E.back);tone(300,.12,'square',.05);tone(240,.16,'square',.05,.12)}
const booms=[]
function boom(o){booms.push({x:26+28*o.x-8,y:184+32*o.y-8,t0:performance.now()});tone(90,.35,'sawtooth',.09);tone(60,.4,'square',.07,.05);buzz([25,20,40])}
// destroyed in time by an alignment, a cascade or a special orb: it hits the enemy like a single shot of its colour
function defuse(o){
 const e=o.t;o.un=0;foe.unw=UN.WAIT+1;boom(o);flyer(cellPt(Math.round(o.y),Math.round(o.x)),foeCenter(),ELEM[e].fx,120,300,9)
 pending.push((async()=>{await wait(430);if(foe?.hp>0){view.shake=performance.now()+200;hitFoe(e,shotDmg(1,e),false);hud()}})())}
// after each swap: the counter goes down, at zero it blows up on Pod and never kills
async function unStep(){
 const o=unCell()
 if(!o){if(--foe.unw>0)return;unBorn();return wait(200)}
 if(--o.un>0){tone(o.un===1?700:440,.07,'square',.04);if(o.un===1)tone(700,.07,'square',.04,.12);return}
 foe.unw=UN.WAIT;boom(o);const r=Math.round(o.y),c=Math.round(o.x),t0=o.t;o.sc=0
 o.t=[0,1,2,3].filter(t=>t!==t0).sort(()=>Math.random()-.5).find(t=>{o.t=t;return!matchAt(r,c)})??t0
 flyer(cellPt(r,c),slimCenter(),'#ff9a3c',60,300,9);tween(o,{sc:1},260,E.back,420)
 await wait(380);const d=Math.min(UN.DMG,Math.max(0,S.hp-1));S.hp-=d;view.slimHurt=performance.now();view.shake=view.slimHurt+280;float(slimX(),GY-48,'−'+d,'#ff6f8a',1);burst(...slimCenter(),'#ff9a3c',14);buzz(60);hud();await wait(330)}
// the enemy leaves with its nets and its unstable orb
function dropMods(){for(const o of grid.flat())if(o)o.un=o.web=0}
// arrival: name, icon and one sentence for each module, without stopping the game
const MOD_MS=2600
function announce(){view.md=foe.mods?.length?{l:foe.mods,t0:Math.max(performance.now(),view.ban?view.ban.t0+1700:0)}:null}
function drawModCard(c,now){
 const d=view.md;if(!d||!foe)return;const u=now-d.t0;if(u<0)return;const i=Math.floor(u/MOD_MS);if(i>=d.l.length){view.md=null;return}
 const v=(u%MOD_MS)/MOD_MS,out=v<.05||v>.95,m=MODS[d.l[i]],n=m.n.toUpperCase(),w=glyphs(n,'#fff4de',9).tw,x=108-Math.round((w+18)/2)
 c.globalAlpha=out?.5:.94;c.fillStyle='#2d2623';c.fillRect(-OX,31,W0,31);c.fillStyle='#ff9a3c';c.fillRect(-OX,31,W0,1);c.fillRect(-OX,61,W0,1);c.globalAlpha=out?.6:1
 blit(SP['mod/module-'+d.l[i]],x,34);txt(n,x+18,37,'#ff9a3c');txt(m.d,108,50,'#fff4de',9,.5);c.globalAlpha=1}

/* ---------- turn logic ---------- */
""")
# same effects as the former abilities
rep("foe.ab==='resist'?.25:foe.ab==='shield'?.5:1","foe.ab==='resist'?.25:abIs('shield')?.5:1")
rep("else if(foe.ab==='resist'||foe.ab==='shield')float","else if(foe.ab==='resist'||abIs('shield'))float")
rep("if(foe.ab==='regen'&&foe.hp<foe.life)","if(abIs('regen')&&foe.hp<foe.life)")
rep("if(foe.ab==='drain')","if(abIs('drain'))")
rep("if(foe.ab==='rage')","if(abIs('rage'))")
rep("if(foe.ab==='web'){const free=grid.flat().filter(o=>!o.web&&!o.sp)","if(abIs('web')){const free=grid.flat().filter(o=>!o.web&&!o.sp&&!o.un)")
rep("  if(bossIs(1))bossStir();else if(foe.count<=0){","  if(mod(UNS))await unStep()\n  if(bossIs(1))bossStir();else if(foe.count<=0){")
# an unstable orb never turns into a special one: that one is born on another orb of the alignment
rep("make=new Map()\n","make=new Map(),moved=new Map()\n")
rep("   const pos=inter||(combo===1&&swap&&run.cells.find(([r,c])=>swap.some(s=>s[0]===r&&s[1]===c)))||run.cells[1]\n","""   let pos=inter||(combo===1&&swap&&run.cells.find(([r,c])=>swap.some(s=>s[0]===r&&s[1]===c)))||run.cells[1]
   if(grid[pos[0]][pos[1]].un){const q=K(...pos),near=(a,b)=>Math.abs(a[0]-pos[0])+Math.abs(a[1]-pos[1])-Math.abs(b[0]-pos[0])-Math.abs(b[1]-pos[1])
    if(!moved.has(q))moved.set(q,run.cells.filter(([r,c])=>!grid[r][c].un).sort(near)[0]);pos=moved.get(q)}
""")
rep("o=grid[r][c];count[o.t]++\n","o=grid[r][c];count[o.t]++;if(o.un)defuse(o)\n")
rep("  if(o.web){const X=Math.round(x)","""  if(o.un){const f=SP['mod/cadre-'+(o.un>1?o.un:RM.matches||now%400<200?'1a':'1b')];if(f?.width){if(o.sc===1)blit(f,x,y);else{const s=Math.round(25*o.sc);g.drawImage(f,Math.round(x+12.5-s/2),Math.round(y+12.5-s/2),s,s)}}}
  if(o.web){const X=Math.round(x)""")
rep(" g.restore()\n}\nfunction loop(now)",""" g.restore()
 g.save();g.translate(OX,OY);for(let i=booms.length;i--;){const b=booms[i],k=Math.floor((now-b.t0)/60);if(k>5){booms.splice(i,1);continue}strip(SP['mod/explosion-planche-6'],RM.matches?2:Math.max(0,k),6,b.x,b.y)}g.restore()
}
function loop(now)""")
# icons beside the enemy
rep(" if(deck.dark>0){c.globalAlpha=deck.dark;"," if(foe?.mods&&foe.hp>0&&view.a>.9&&view.sc>.9&&!S.camp&&deck.to===null)foe.mods.forEach((k,i)=>blit(SP['mod/module-'+k],194,GY-46+16*i))\n if(deck.dark>0){c.globalAlpha=deck.dark;")
rep(" c.restore();c.save();c.translate(OX,OY);drawHud(now);c.restore()\n"," drawModCard(c,now)\n c.restore();c.save();c.translate(OX,OY);drawHud(now);c.restore()\n")
rep("if(f.known&&!foeTurn&&!view.ban&&","if(f.known&&!foeTurn&&!view.ban&&!(view.md&&now>=view.md.t0)&&")
rep("foe.hp=foe.life;const resumed=","foe.hp=foe.life;foe.mods=pickMods(foe,guard);foe.unw=0;view.md=null;dropMods();const resumed=")
rep(" busy=false;hud();armHint()\n if(!S.p){S.tm=0;"," announce();if(mod(UNS)){unBorn();await wait(200)}\n busy=false;hud();armHint()\n if(!S.p){S.tm=0;")
rep("async function captured(){\n","async function captured(){\n dropMods();view.md=null\n")
rep("async function knockout(){\n","async function knockout(){\n dropMods();view.md=null\n")
rep("<p>'+AB[foe.ab]+'</p><p>'+(foe.boss","'+(foe.mods?.length?foe.mods.map(k=>'<p>'+img(SPR['mod/module-'+k],26)+' <b>'+MODS[k].n+'</b> : '+MODS[k].d+'</p>').join(''):'<p>'+AB[foe.ab]+'</p>')+'<p>'+(foe.boss")
# live reload of the page: same modules and counters
rep("guard:foe.guard},g:grid.map(r=>r.map(o=>[o.t,o.sp,o.web|0]))","guard:foe.guard,mods:foe.mods,unw:foe.unw},g:grid.map(r=>r.map(o=>[o.t,o.sp,o.web|0,o.un|0]))")
rep("row.map(([t,sp,w],c)=>Object.assign(cell(t),{sp,web:w,","row.map(([t,sp,w,un],c)=>Object.assign(cell(t),{sp,web:w,un,")
rep("guard:d.foe.guard};setDeck","guard:d.foe.guard,mods:d.foe.mods||[],unw:d.foe.unw};setDeck")
open('template.html','w').write(t)
