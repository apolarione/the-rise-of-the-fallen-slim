# Choice of the first robot (Orange, Bleu or Vert) on the Skin screen; order and levels of the skins follow it.
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

# --- the three starting robots share one effect
rep(" {k:'orange',lv:1,d:["," {k:'orange',lv:1,all:1,d:[")
ALL="d:['Tous les orbes chargent','la Puissance 12,5 % plus vite.']"
rep("{k:'vert',lv:5,el:3,d:['Les orbes Bio chargent','la Puissance 50 % plus vite.']}","{k:'vert',lv:5,all:1,"+ALL+"}")
rep("{k:'bleu',lv:10,el:1,d:['Les orbes Cryo chargent','la Puissance 50 % plus vite.']}","{k:'bleu',lv:10,all:1,"+ALL+"}")
rep("k.k==='orange'?1.125","k.all?1.125")

# --- G.start: robot chosen for this progression. The two others come at levels 5 and 10.
rep("const skinBy=k=>","""const STARTS=['orange','bleu','vert'],SKIN_NUM=SKINS.map(s=>s.k)
function skinOrder(){SKINS.find(s=>s.k===G.start).lv=1;['orange','vert','bleu'].filter(k=>k!==G.start).forEach((k,i)=>SKINS.find(s=>s.k===k).lv=[5,10][i]);SKINS.sort((a,b)=>a.lv-b.lv)}
const skinBy=k=>""")
# saves made before the choice existed started with Orange
rep("if(!SKINS.some(s=>s.k===G.skin))G.skin='orange'","""if(!SKINS.some(s=>s.k===G.skin))G.skin='orange'
if(!STARTS.includes(G.start))G.start=G.started||G.tuto||G.run?'orange':null
if(G.start)skinOrder()""")
rep("  if(skip){G.tuto=1;G.garou=1;G.skip=1;save()}\n  return(G.tuto?prepare():Promise.resolve()).then(()=>newRun())})",
"""  return(G.start?Promise.resolve():openSkin(STARTS)).then(()=>{if(skip){G.tuto=1;G.garou=1;G.skip=1;save()}return G.tuto?prepare():null}).then(()=>newRun())})""")

# --- touch list: `sign` -1 when the selection follows the finger, turn(i) on each new line
rep("const p=g.p-(e.clientY-g.y)/AK/this.step","const p=g.p-(this.sign||1)*(e.clientY-g.y)/AK/this.step")
rep("?-(b[1]-a[1])/dt/AK/this.step:0","?-(this.sign||1)*(b[1]-a[1])/dt/AK/this.step:0")
rep("if(this.i!==this.on){this.label();","if(this.i!==this.on){this.label();this.turn?.(this.i);")

# --- line of the skin list; its number is its place in this player's list
rep("/* ---------- Skin screen ---------- */","""/* ---------- Skin screen ---------- */
const SKIN_IMG={}
function skinLine(k,suf,i){const im=SP['skin/skin-'+k+suf],from=SP['skin/skin-'+SKIN_NUM[i]+suf];if(SKIN_NUM[i]===k||!im?.width||!from?.width)return im
 return SKIN_IMG[k+suf+i]??=(()=>{const c=document.createElement('canvas'),w=c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);g.clearRect(w-34,0,25,7);g.drawImage(from,w-34,0,25,7,w-34,0,25,7);return c})()}
// first choice: the lines stay in place, the selection moves
const pickY=(i,m)=>207+28*i+(i>m?4:0)""")
rep("function openSkin(){return new Promise(res=>{if(SC?.n==='skin')return res();const was=busy;busy=true\n const roll=new Roll({",
"""// pick: names of the robots to choose from at the very start; the screen then closes only on a choice
function openSkin(pick){return new Promise(res=>{if(SC?.n==='skin')return res();const was=busy;busy=true
 if(pick){const roll=new Roll({n:()=>pick.length,step:28,sign:-1,at:Math.max(0,pick.indexOf(G.skin)),hit(y){const m=this.i,k=pick.findIndex((_,i)=>y>=pickY(i,m)&&y<pickY(i,m)+(i===m?32:28));return k<0?null:k},name:i=>'Robot '+skinName({k:pick[i]})+'. Même capacité pour les trois. Appuie encore pour choisir.',
   turn(i){G.skin=pick[i];placeSC()},act(i){G.skin=G.start=pick[i];skinOrder();save();tone(880,.16,'triangle',.1);popSC()}}),y=()=>pickY(roll.i,roll.i)
  G.skin=pick[roll.i]
  return pushSC({n:'skin',pick,roll,area:[43,60,130,245],draw:drawSkin,back(){},res:()=>{busy=was;hud();res()},
   b:[{id:'kUp',get r(){return[4,y()-13,38,31]},l:'Robot précédent',f:()=>roll.move(-1)},{id:'kDown',get r(){return[4,y()+18,38,31]},l:'Robot suivant',f:()=>roll.move(1)},gearBtn()]})}
 const roll=new Roll({""")
rep("R=SC.roll,s=SKINS[R.i],ok=skinOpen(s),n=SKINS.length\n headPod()","R=SC.roll,pick=SC.pick,s=pick?skinBy(pick[R.i]):SKINS[R.i],ok=pick||skinOpen(s),n=SKINS.length,ay=pick?pickY(R.i,R.i)+9:244\n headPod()")
rep("blit(K('fleche-haut'),lx(22,13),244);blit(K('fleche-bas'),lx(22,13),256)\n","""blit(K('fleche-haut'),lx(22,13),ay);blit(K('fleche-bas'),lx(22,13),ay+12)
 if(pick){pick.forEach((k,i)=>blit(skinLine(k,i===R.i?'-choisi':'',i),i===R.i?43:54,pickY(i,R.i)));txt('Même capacité pour les trois.',108,307,ink,9,.5);txt('Appuie encore pour choisir.',108,319,ink,9,.5);return drawGear()}
""")
rep("blit(K('skin-'+q.k+(skinOpen(q)?'-choisi':'-bloque')),43,235+y);else blit(K('skin-'+q.k),54,237+y)","blit(skinLine(q.k,skinOpen(q)?'-choisi':'-bloque',k),43,235+y);else blit(skinLine(q.k,'',k),54,237+y)")
open('template.html','w').write(t);print('ok33')
