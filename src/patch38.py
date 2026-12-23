# The four orbs and the special orbs are explained; a weakness always shows its name and its orb (BIBLE-SF.md § 0.6 quindecies B).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("function playOrbs(cv,run)","""// picture of an orb for the texts, in the colours chosen by the player
const orbImg=(e,h=25,k='')=>'<img class="orbe" src="'+SPR[(G.dal?'dal/':'ui/')+'orbe-'+EL[e]+k]+'" alt="" style="height:'+h+'px">'
// name of an element in the colour of its orb: plasma is red, its effects are orange
const EC=i=>i?ELEM[i].fx:'#ff7468'
const FOUR=()=>({h:'LES 4 ORBES',html:'<div class="o4">'+ELEM.slice(0,4).map((e,i)=>'<div>'+orbImg(i,50)+'<span><b style="color:'+EC(i)+'">'+e.name+'</b><br>'+['rouge','bleu','jaune','vert'][i]+'</span></div>').join('')+'</div>',end:'Vise la couleur que le <b>Scan</b> affiche :<br><b>dégâts ×2,5.</b>'})
/* SPECIAL ORBS scene, 140 x 112 px (5 x 4 orbs): for each one, the finger makes the alignment, the special orb is born,
   the holes fill up, it lines up again with its colour and clears its area.
   g: rows of the grid, a > b: move, run: orbs of the alignment, fill: what falls in, hit: cleared at the end */
const SPD=[
 {sp:1,el:1,g:['IBPPI','BCPIB','CICCP','IBPBI'],a:[1,1],b:[2,1],run:[20,21,22,23],fill:{20:1,22:1,23:3},lit:[20,21,22],hit:[20,21,22,23,24]},
 {sp:2,el:0,g:['IBPCI','CIBPC','BIPIB','CBPCI'],a:[1,3],b:[1,2],run:[2,12,22,32],fill:{2:0,22:0,32:2},lit:[2,12,22],hit:[2,12,22,32]},
 {sp:3,el:3,g:['ICBIC','PBPBI','CIBPC','IPBCP'],a:[0,2],b:[1,2],run:[11,12,13,22,32],fill:{11:3,13:3,22:2,32:1},lit:[11,12,13],hit:[1,2,3,11,12,13,21,22,23]}]
const SPD_T=3400,SPK=['','-ligne','-colonne','-bombe']
function drawHand(g,x,y){HAND.forEach((l,j)=>[...l].forEach((q,i)=>{if(q!=='.'){g.fillStyle=q==='#'?'#0a2a48':'#d8f1ff';g.fillRect(Math.round(x)+i,Math.round(y)+j,1,1)}}))}
function drawSpecial(g,i,u){
 const d=SPD[i],D=G.dal?'dal/':'ui/',old=ux,P=(a,b)=>Math.max(0,Math.min(1,(u-a)/(b-a))),K=(r,c)=>r*10+c,ka=K(...d.a),kb=K(...d.b),slide=E.io(P(400,800)),gone=P(2500,2750)
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.imageSmoothingEnabled=false;g.clearRect(0,0,140,112);ux=g
 try{
  for(let r=0;r<4;r++)for(let c=0;c<5;c++){const k=K(r,c),X=1+28*c,Y=1+28*r;let e='PCIB'.indexOf(d.g[r][c]),x=X,y=Y,s=25,n='',sp=0
   blit(UI('orbe-vide'),X,Y)
   if(k===ka||k===kb){const o=k===ka?d.b:d.a,q=k===ka?d.a:d.b
    if(slide<1){x+=28*(o[1]-q[1])*slide;y+=28*(o[0]-q[0])*slide;if(k===ka&&u>250)n='-selection'}else e='PCIB'.indexOf(d.g[o[0]][o[1]])}
   if(d.run.includes(k)){
    if(k===kb&&u>=1200){e=d.el;sp=d.sp;s=Math.round(25*(.6+.4*E.back(P(1200,1450))))}
    else if(u>=1400){e=d.fill[k]??e;y-=10*(1-P(1400,1700));s=u<1430?0:25}
    else if(u>=1200)s=Math.round(25*(1-P(1200,1380)));else if(u>=800)n='-aligne'}
   if(u>=2150&&d.lit.includes(k))n='-aligne'
   if(gone&&d.hit.includes(k))s=Math.round(25*(1-gone))
   if(s>1){const im=SP[D+'orbe-'+EL[e]+SPK[sp]+(sp&&n==='-selection'?'':n)];if(im?.width)g.drawImage(im,Math.round(x+12.5-s/2),Math.round(y+12.5-s/2),s,s)}}
  // area it clears: outlined first, then the beam
  if(u>=2150&&u<2900){const[a,b,w,h]=d.sp===1?[0,56,140,27]:d.sp===2?[56,0,27,111]:[28,0,83,83];g.fillStyle='#d8f1ff'
   if(u<2500)for(const q of[[a,b,w,1],[a,b+h-1,w,1],[a,b,1,h],[a+w-1,b,1,h]])g.fillRect(...q)
   else{const v=P(2500,2900),q=Math.round(12*(1-v));g.globalAlpha=1-v*.6;if(q>0){if(d.sp===1)g.fillRect(a,b+13-(q>>1),w,q);else if(d.sp===2)g.fillRect(a+13-(q>>1),b,q,h);else{const R=Math.round(12+29*v);for(const z of[[-R,-R,2*R,2],[-R,R-2,2*R,2],[-R,-R,2,2*R],[R-2,-R,2,2*R]])g.fillRect(69+z[0],41+z[1],z[2],z[3])}}g.globalAlpha=1}}
  if(u>=100&&u<1100){const[r,c]=[0,1].map(j=>d.a[j]+(d.b[j]-d.a[j])*slide);g.globalAlpha=u<200||u>1000?.5:1;drawHand(g,1+28*c+9,1+28*r+13+8*(1-E.out(P(100,360)))+8*P(850,1100));g.globalAlpha=1}
 }finally{ux=old}}
// reduced motion: one still picture for each special orb, just before it clears its area
function playSpecial(c,run){const cv=c.querySelector('canvas.sp3'),L=[...c.querySelectorAll('.spl>div')];if(!cv)return;const g=cv.getContext('2d'),t0=performance.now(),f=()=>{if(run!==crtRun)return
 const u=performance.now()-t0,i=Math.floor(u/SPD_T)%3;drawSpecial(g,i,RM.matches?2300:u%SPD_T);L.forEach((e,j)=>e.classList.toggle('on',i===j));requestAnimationFrame(f)};f()}
const SPECIAL=()=>({h:'<span>ORBES SPÉCIAUX</span>',html:'<canvas class="sp3" width="140" height="112" role="img" aria-label="Un alignement crée un orbe spécial, qui détruit ensuite sa zone."></canvas><div class="spl">'+[[1,'LIGNE','4 à l’horizontale','la rangée'],[0,'COLONNE','4 à la verticale','la colonne'],[3,'BOMBE','5, ou un angle en L ou en T','les 8 cases autour']].map(([e,n,q,z],i)=>'<div>'+orbImg(e,50,SPK[i+1])+'<span><b>'+n+'</b> : '+q+'.<br>Détruit '+z+'.</span></div>').join('')+'</div>',end:'Aligne-le avec <b>sa couleur</b> pour le déclencher.',play:playSpecial})
// shown once, also to older saves and to players who skip the tips
async function lesson(k,o){if((G.learn??={})[k])return;G.learn[k]=1;save();coach(o());await coachGone()}
function playOrbs(cv,run)""")
rep("+(o.p?'<p>'+o.p+'</p>':'')+(o.anim||[])","+(o.p?'<p>'+o.p+'</p>':'')+(o.html||'')+(o.anim||[])")
rep("playOrbs(c.querySelector('canvas.orbs'),run);","playOrbs(c.querySelector('canvas.orbs'),run);o.play?.(c,run);")
rep(" busy=true;hud();view.ban=null;view.robotAct=5;"," busy=true;hud();await lesson('orb4',FOUR);view.ban=null;view.robotAct=5;")
rep("""tween(o,{sc:1},260,E.back)
   }
  await wait(240)
""","""tween(o,{sc:1},260,E.back)
   }
  await wait(240)
  if(make.size)await lesson('orbsp',SPECIAL)
""")
rep("[['Apparence'],['Équipe'],['Inventaire'],['Plan de la station']","[['Apparence'],['Équipe'],['Inventaire'],['Orbes'],['Plan de la station']")
rep("()=>$('stars').onclick(),()=>$('map').onclick()","()=>$('stars').onclick(),()=>coach({...FOUR(),after(){coach(SPECIAL())}}),()=>$('map').onclick()")
# weakness: its name under the icon of the header, the orb itself after a scan and in the texts
rep("""[['FAIBLESSE '+ELEM[f.weak].name.toUpperCase(),ELEM[f.weak].fx],['PV '""","""blit(SP[(G.dal?'dal/':'ui/')+'orbe-'+EL[f.weak]],5,41);[['FAIBLESSE','#fff4de',34],[ELEM[f.weak].name.toUpperCase(),EC(f.weak),34],['PV '""")
rep("].forEach(([s,k],i)=>txt(s,6,43+11*i,k,9,0,ink))}}","].forEach(([s,k,x=6],i)=>txt(s,x,(i<2?44:48)+11*i,k,9,0,ink))}}")
rep("  let n=cubeTxt(f.name).toUpperCase();if(","""  if(f.known){const s=ELEM[f.weak].name.toUpperCase(),w=glyphs(s,EC(f.weak),9).tw;c.fillStyle=ink;c.fillRect(135-w,36,w+7,11);c.fillRect(136-w,47,w+6,1);txt(s,139,39,EC(f.weak),9,1)}
  let n=cubeTxt(f.name).toUpperCase();if(""")
rep("Faiblesse : <b>'+ELEM[foe.weak].name+' ×2,5</b>","Faiblesse : '+orbImg(foe.weak)+' <b>'+ELEM[foe.weak].name+' ×2,5</b>")
rep("coach({h:'FAIBLESSE',p:'Cerbère craint le <b>cryo</b>.',","coach({h:'FAIBLESSE',p:'Cerbère craint le <b>cryo</b>.',html:orbImg(1,50),")
rep("'Seul le <b>cryo</b> le blesse vraiment. Réessaie !'","'Seul le '+orbImg(1)+' <b>cryo</b> le blesse vraiment. Réessaie !'")
rep("#coach canvas.orbs{width:232px;height:128px;margin:0;flex:none}","""#coach h1 span{font-size:20px;line-height:1.5}img.orbe{image-rendering:pixelated;vertical-align:middle}#coach .o4{display:grid;grid-template-columns:auto auto;gap:20px 28px;text-align:left}#coach .o4>div,#coach .spl>div{display:flex;align-items:center;gap:12px}
#coach .spl{display:flex;flex-direction:column;gap:6px;text-align:left;line-height:1.25}#coach .spl>div{padding:3px 8px 3px 3px;border:2px solid #0000}#coach .spl>.on{border-color:#4db8ff;background:#0a2a48}#coach .spl img{flex:none}
#coach canvas.sp3{width:280px;height:224px;margin:0;flex:none}@media(max-height:760px){#coach canvas.sp3{width:140px;height:112px}}@media(max-height:600px){#coach .o4{gap:8px 28px}#coach .spl{gap:0}#coach .spl img{height:25px!important}}
#coach canvas.orbs{width:232px;height:128px;margin:0;flex:none}""")
open('template.html','w').write(t)
