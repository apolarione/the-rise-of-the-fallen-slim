# ORBES tutorial: a small animated scene drawn with the pictures of the game (BIBLE-SF.md § 0.6 undecies).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("coach({h:'ORBES',p:","coach({h:'ORBES',orbs:1,p:")
rep("+(o.end?'<p>'+o.end+'</p>':'')}","+(o.orbs?'<canvas class=\"orbs\" width=\"116\" height=\"64\" role=\"img\" aria-label=\"Trois orbes s’alignent, la barre Puissance monte.\"></canvas>':'')+(o.end?'<p>'+o.end+'</p>':'')}")
rep("function crt(o){","""// ORBES scene, 116 x 64 px, one loop = ORB_T ms: the finger slides the 4th orb, three align, burst, and feed the gauge
const ORB_T=3300,ORB_E=1
const HAND=['..##.....','.#oo#....','.#oo#....','.#oo#....','.#oo###..','.#oooo##.','##oooooo#','#ooooooo#','#ooooooo#','.#oooooo#','..#ooooo#','..######.']
// what an alignment of three really gives to this robot, in gauge points
const orbGain=()=>{const k=skinBy(curSkin());return 3*PW_SWAP*(k.all?1.125:k.el===ORB_E?1.5:1)}
function drawOrbs(g,u){
 const D=G.dal?'dal/':'ui/',old=ux,P=(a,b)=>Math.max(0,Math.min(1,(u-a)/(b-a))),X=i=>3+28*i,Y=30,col=ELEM[ORB_E].fx
 const slide=E.io(P(650,1050)),lit=u>=1100,pop=P(1500,1720),pts=orbGain()*P(1950,2250),n=Math.floor(pts/PW_NOTCH+1e-6),part=pts/PW_NOTCH-n
 g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.imageSmoothingEnabled=false;g.clearRect(0,0,116,64);ux=g
 try{
  txt('PUISSANCE',58,1,'#9adcff',5,.5);g.fillStyle='#4db8ff';g.fillRect(33,9,49,13);g.fillStyle='#050b14';g.fillRect(34,10,47,11)
  strip(UI('puissance-'+(pts>0?EL[ORB_E]:'neutre')+'-planche-8'),n,8,34,10)
  if(n<7&&part>.01){g.fillStyle=ELEM[ORB_E].dark;g.fillRect(36+6*n,12,Math.max(1,Math.round(5*part)),7)}
  for(let i=0;i<4;i++)if(slide===0||slide===1)blit(UI('orbe-vide'),X(i),Y)
  // the orb in the way goes right while the 4th one takes its place
  blit(SP[D+'orbe-plasma'],Math.round(X(2)+28*slide),Y)
  const orb=im=>[0,1,3-slide].forEach((c,i)=>{const s=pop?Math.round(25*(pop<.35?1+pop*.7:1.25*(1-(pop-.35)/.65))):25;if(s>1)g.drawImage(SP[D+'orbe-'+EL[ORB_E]+(lit?'-aligne':i===2&&u>=480&&u<1100?'-selection':'')],Math.round(X(c)+12.5-s/2),Math.round(Y+12.5-s/2),s,s)})
  orb()
  // sparks round each orb, then the energy flies to the gauge
  if(u>=1500)for(let i=0;i<3;i++)for(let j=0;j<6;j++){const cx=X(i)+12.5,cy=Y+12.5,a=j*1.047+i*.6
   if(j%2){const v=P(1500,1950);if(v>0&&v<1){g.fillStyle='#fff';g.globalAlpha=v>.6?.5:1;g.fillRect(Math.round(cx+Math.cos(a)*22*v),Math.round(cy+Math.sin(a)*15*v),1,1)}}
   else{const v=P(1560+i*50+j*25,2000+i*50+j*25),e=v*v;if(v>0&&v<1){const mx=cx+Math.cos(a)*30,my=Y-2,k=1-e;g.fillStyle=col;g.globalAlpha=1;g.fillRect(Math.round(k*k*cx+2*k*e*mx+e*e*39)-1,Math.round(k*k*cy+2*k*e*my+e*e*15)-1,3,3)}}}
  g.globalAlpha=1
  // finger: comes, presses, slides, leaves
  if(u>=120&&u<1400){const hx=X(3-slide)+9,hy=Y+13+Math.round(8*(1-E.out(P(120,480)))+8*P(1150,1400));g.globalAlpha=u<220||u>1300?.5:1
   HAND.forEach((l,y)=>[...l].forEach((q,x)=>{if(q!=='.'){g.fillStyle=q==='#'?'#0a2a48':'#d8f1ff';g.fillRect(Math.round(hx)+x,hy+y,1,1)}}));g.globalAlpha=1}
 }finally{ux=old}}
// reduced motion: the three orbs in line and the gauge already filled
function drawOrbsStill(g){drawOrbs(g,1450);const old=ux,pts=orbGain(),n=Math.floor(pts/PW_NOTCH+1e-6),part=pts/PW_NOTCH-n;g.clearRect(0,56,116,8);ux=g;try{strip(UI('puissance-'+EL[ORB_E]+'-planche-8'),n,8,34,10);if(n<7&&part>.01){g.fillStyle=ELEM[ORB_E].dark;g.fillRect(36+6*n,12,Math.max(1,Math.round(5*part)),7)}}finally{ux=old}}
function playOrbs(cv,run){if(!cv)return;const g=cv.getContext('2d'),t0=performance.now(),f=()=>{if(run!==crtRun)return;if(RM.matches)drawOrbsStill(g);else drawOrbs(g,(performance.now()-t0)%ORB_T);requestAnimationFrame(f)};f()}
function crt(o){""")
rep(" const run=++crtRun,sh=robotSheet();if(sh)"," const run=++crtRun,sh=robotSheet();playOrbs(c.querySelector('canvas.orbs'),run);if(sh)")
rep("@media(prefers-reduced-motion:reduce){#coachbg.show","#coach canvas.orbs{width:232px;height:128px;margin:0;flex:none}@media(min-width:388px) and (min-height:700px){#coach canvas.orbs{width:348px;height:192px}}\n@media(prefers-reduced-motion:reduce){#coachbg.show")
open('template.html','w').write(t);print('ok34')
