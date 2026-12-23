# Missions: change one of the two drawn missions, once per deck, and « Bloque 5 coups » (BIBLE-SF.md § 0.6 quindecies D).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep(" instable:{t:'Détruis 2 orbes instables à temps.',n:2,c:20}}"," instable:{t:'Détruis 2 orbes instables à temps.',n:2,c:20},\n bloque:{t:'Bloque 5 coups.',n:5,c:15}}")
rep("if(ok)float(slimX(),GY-64,'Bloqué','#5ff3ff',1)","if(ok){float(slimX(),GY-64,'Bloqué','#5ff3ff',1);mission('bloque')}")
# S.chg: deck where the change was used, kept in the save of the ascension
rep("function openMissions(){\n","""const canChange=()=>S.chg!==S.p
function changeMission(i){
 if(SC?.n!=='missions'||!canChange()||!G.miss.l[i])return
 const l=G.miss.l,free=Object.keys(MIS).filter(k=>k!==G.miss.last&&!l.some(m=>m.k===k))
 l[i]={k:free[rnd(free.length)],n:0};S.chg=S.p;save();tone(660,.08);tone(880,.12,'triangle',.08,.07);buzz(15);missDom()}
// buttons with their spoken names, and the list for screen readers
function missDom(){
 for(const i of[0,1]){const b=SC.b.find(b=>b.id==='kChg'+i);b.l=canChange()?'Changer la mission : '+MIS[G.miss.l[i].k].t:'Changer : au prochain pont'}
 scDom();for(const i of[0,1])$('kChg'+i).disabled=!canChange()
 $('sov').insertAdjacentHTML('afterbegin','<p class="sr" aria-live="polite">'+missRows().map(m=>m.t+' '+(m.s||m.n+' sur '+m.of)+', '+m.c+' crédits.').join(' ')+'</p>')}
function openMissions(){
""")
rep("""l:'Missions',f:closeMissions},gearBtn()]})
 $('sov').insertAdjacentHTML('afterbegin','<p class="sr">'+missRows().map(m=>m.t+' '+(m.s||m.n+' sur '+m.of)+', '+m.c+' crédits.').join(' ')+'</p>')}""","""l:'Missions',f:closeMissions},gearBtn(),
   ...[0,1].map(i=>({id:'kChg'+i,r:[126,171+72*i,78,44],fix:1,l:'',f:()=>changeMission(i)}))]});missDom()}""")
# the cards are not mirrored for left-handed players, so neither are their buttons
rep("const at=(e,[x,y,w,h])=>{if(e)Object.assign(e.style,{left:(y>150?lx(x,w):x)*AK","const at=(e,[x,y,w,h],fix)=>{if(e)Object.assign(e.style,{left:(y>150&&!fix?lx(x,w):x)*AK")
rep("for(const b of SC.b||[])at($(b.id),b.r)","for(const b of SC.b||[])at($(b.id),b.r,b.fix)")
rep("  if(m.main&&m.s!=='Réussie')txt(","""  if(!m.main){if(!canChange())txt('Au prochain pont',x+w-8,y+51,'#89817a',9,1);else{const on=held('kChg'+(i-1)),bx=x+w-68,by=y+47
   c.fillStyle=on?'#86ffff':'#09cee9';c.fillRect(bx,by,60,14);c.fillStyle=ink;if(!on)c.fillRect(bx+1,by+1,58,12);txt('Changer',bx+30,by+3,on?ink:'#86ffff',9,.5)}}
  if(m.main&&m.s!=='Réussie')txt(""")
# missed main mission: its second text goes on the line above, clear of the status
rep("txt(m.s?'Prochaine ascension':'Pont 3',x+w-8,y+51,'#c6bfb4',9,1)","m.s?txt('Prochaine ascension',x+23,y+36,'#c6bfb4'):txt('Pont 3',x+w-8,y+51,'#c6bfb4',9,1)")
open('template.html','w').write(t)
