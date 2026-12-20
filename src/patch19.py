# Patch 19: the robot pod replaces Slim's sprite (arena, camp, previews).
# Sheets come from robot_sheets.py (spr2/robot_<couleur>.png); the equipped
# crystal picks the colour. Rows: 0 pose, 1 attaque, 2 degats, 3 rafales, 4 tir-charge.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)

# robot sheet, timings and frame picker
rep("function slimSheet(e){\n","""const ROBOT_COL=['rouge','bleu','jaune','vert']
const ROBOT_D=[[90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90,90],[140,90,80,90,90,90,100,60,60,70,70,80,90,100,160],[190,40,50,50,50,50,60,60,60,60,70,70,140],[180,70,70,60,60,70,80,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,60,60,70,70,180],[200,70,70,60,60,80,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,120,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,60,60,70,70,200]]
const ROBOT_SPD=[1,1.1,1,1.5,1.8],ROBOT_T=ROBOT_D.map((d,i)=>d.reduce((a,b)=>a+b)/ROBOT_SPD[i])
function robotSheet(e){const s=SP['robot_'+ROBOT_COL[e??1]];return s&&s.width?s:null}
function robotFrame(now){
 const h=now-view.slimHurt,a=now-view.slimAtk,act=view.robotAct||1
 let row=0,t=now%ROBOT_T[0]
 if(a>=0&&a<ROBOT_T[act]){row=act;t=a}
 if(h>=0&&h<ROBOT_T[2]&&!(row&&a<h)){row=2;t=h}
 const d=ROBOT_D[row],k=ROBOT_SPD[row];let i=0;t*=k;while(i<d.length-1&&t>=d[i]){t-=d[i];i++}return[i,row]}
function slimSheet(e){return robotSheet(e)}
function slimSheetOld(e){
""")

# arena: draw the robot (hover above ground, faces the monster)
rep(""" const sh=slimSheet(S.aff??1)
 if(sh){
  const hop=Math.max(0,1-(now-view.slimHop)/380),[f,row]=slimFrame(now),k=.82,w=SW*k,h=SH*k
  const hurt=now-view.slimHurt<450&&Math.floor(now/60)%2
  c.globalAlpha=hurt?.35:1
  c.drawImage(sh,f*SW,row*SH,SW,SH,Math.round(X-w/2+Math.sin(hop*Math.PI)*8),Math.round(GY+2-59*k-Math.sin(hop*Math.PI)*10),w,h)
  c.globalAlpha=1;c.imageSmoothingEnabled=false}""",""" const sh=robotSheet(S.aff??1)
 if(sh){
  const hop=Math.max(0,1-(now-view.slimHop)/380),[f,row]=robotFrame(now),k=.86,w=SW*k,h=SH*k
  c.drawImage(sh,f*SW,row*SH,SW,SH,Math.round(X+(wolfUp()?7:0)-w/2+Math.sin(hop*Math.PI)*6),Math.round(GY-1-63*k-Math.sin(hop*Math.PI)*10),w,h)
  c.imageSmoothingEnabled=false}""")

# swap attack: pick the animation from the size of the match
rep(""" view.slimAtk=view.wolfAtk=performance.now()
 setTimeout(()=>{tone(90,.18,'sawtooth',.06);buzz(25)},420)""",""" {const rs=findRuns(),L=Math.max(...rs.map(r=>r.cells.length)),sp=rs.some(r=>r.cells.some(([y,x])=>grid[y][x].sp))
  view.robotAct=L>=5||sp?4:L===4||rs.length>1?3:1}
 view.slimAtk=view.wolfAtk=performance.now()
 setTimeout(()=>{tone(90,.18,'sawtooth',.06);buzz(25)},420)""")

# star throw: claw swing
rep(" view.slimHop=view.slimAtk=performance.now();tone(600,.1)"," view.robotAct=1;view.slimHop=view.slimAtk=performance.now();tone(600,.1)")

# camp: robot idles next to the fire
rep(" if(SP.slim_campfire){const i=Math.floor(t/190)%6;g.drawImage(SP.slim_campfire,i*64,0,64,64,CAMP.slim[0]-48,CAMP.slim[1]-90,96,96)}",
""" {const rs=robotSheet(S.aff??1);if(rs){let q=t%ROBOT_T[0],i=0;while(i<23&&q>=ROBOT_D[0][i]){q-=ROBOT_D[0][i];i++};g.drawImage(rs,i*64,0,64,64,CAMP.slim[0]-42,CAMP.slim[1]-86,84,84)}
  else if(SP.slim_campfire){const i=Math.floor(t/190)%6;g.drawImage(SP.slim_campfire,i*64,0,64,64,CAMP.slim[0]-48,CAMP.slim[1]-90,96,96)}}""")

open('template.html','w').write(t);print('ok19')
