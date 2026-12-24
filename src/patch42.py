# Pixel art effects for the four shots and the counter-attack (BIBLE-SF.md § 0.6 sexdecies).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("function hitFoe(e,dmg,charged){","""/* ---------- effects of the shots ---------- */
// n images, ms each, o origin in the image (put on the target), d target from foeX(), GY; rm image kept for reduced motion
const TIR={
 plasma:{im:'tir-plasma-planche-14',n:14,ms:40,o:[35,35],d:[-8,-30],rm:4},
 cryo:{im:'tir-cryo-impact-planche-12',n:12,ms:45,o:[32,56],d:[-14,-7],rm:3},
 ion:{im:'tir-ion-planche-14',n:14,ms:40,o:[68,35],d:[-16,-30],rm:4},
 bio:{im:'tir-bio-impact-planche-12',n:12,ms:45,o:[35,35],d:[-6,-30],rm:3},
 contre:{im:'contre-attaque-planche-9',n:9,ms:40,o:[35,61],d:[-14,-4],rm:2},
 lance:{im:'tir-cryo-lance-planche-4',n:4,ms:40,o:[46,11],d:[-16,-30]},
 jet:{im:'tir-bio-projectile-planche-4',n:4,ms:40,o:[36,11],d:[-22,-30]}}
// FLY: flight of a projectile. ARC: the ion arc leaves this long before the hit, and is on the enemy at the hit
const FLY=150,ARC=120,SHOT=[null,'lance','ion','jet'],HIT=['plasma','cryo',null,'bio'],tirIm=k=>SP['tir/'+TIR[k].im]
// hand of Pod: it is not always as far from the enemy
const handX=()=>slimX()+28,HANDY=GY-36
function tir(k,delay=0){if(!tirIm(k)?.width)return false
 const q=TIR[k],rm=RM.matches;if(rm&&q.rm==null)return true
 arenaFx.push({tir:k,x:foeX()+q.d[0],y:GY+q.d[1],hx:handX(),hy:HANDY,t0:performance.now()+delay,dur:rm?240:k==='lance'||k==='jet'?FLY:q.n*q.ms,rm});return true}
// what leaves the hand, called FLY ms before the hit
const tirGo=e=>!!SHOT[e]&&tir(SHOT[e],e===2?RM.matches?FLY:FLY-ARC:0)
// height of the ion arc, column by column, to tie it to the hand
let ionY=null
function ionArc(im){const w=im.width/14,c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const d=g.getImageData(0,0,im.width,im.height).data
 return Array.from({length:7},(_,f)=>{let y=35;return Array.from({length:42},(_,x)=>{let s=0,n=0;for(let j=0;j<im.height;j++)if(d[(j*im.width+f*w+x)*4+3]){s+=j;n++}return y=n?s/n:y})})}
function drawTir(c,f,now){
 const q=TIR[f.tir],im=tirIm(f.tir),w=im.width/q.n,h=im.height,u=now-f.t0,i=f.rm?q.rm:Math.min(q.n-1,Math.floor(u/q.ms)),x=Math.round(f.x-q.o[0]),y=Math.round(f.y-q.o[1])
 if(q.rm==null){ // projectile: comes out of the hand, then flies to the enemy
  const p=Math.min(1,u/(FLY-10)),tx=Math.round(lerp(f.hx+14,f.x,p)),X=tx-q.o[0],Y=Math.round(lerp(f.hy,f.y,p))-q.o[1],cut=Math.max(0,f.hx-X);if(cut<w)c.drawImage(im,i*w+cut,0,w-cut,h,X+cut,Y,w-cut,h);return}
 if(f.tir!=='ion'||i>6){c.drawImage(im,i*w,0,w,h,x,y,w,h);return}
 // ion: the burst as drawn, the arc before it made longer or shorter by whole columns, never scaled
 c.drawImage(im,i*w+42,0,w-42,h,x+42,y,w-42,h)
 ionY??=ionArc(im);const n=x+42-f.hx,A=ionY[i];if(n<=0)return
 const src=k=>n<42?i?42-n+k:k:Math.floor(k*42/n),off=f.hy-y-A[src(0)]
 for(let k=0;k<n;k++)c.drawImage(im,i*w+src(k),0,1,h,f.hx+k,y+Math.round(off*(1-k/n)),1,h)}

// fx: 'contre' for the counter-attack, 1 for a shot, nothing for the unstable orb
function hitFoe(e,dmg,charged,fx){""")
# the number stays on the effect, also for a single shot: higher, it was half hidden by the edge of the scene
rep("float(foeX(),charged?GY-32:top-2,","float(foeX(),charged||fx?GY-32:top-2,")
rep("weak?'#ffe35c':'#fff','big');burst(...foeCenter(),ELEM[e].fx,charged?22:8)\n  spawnFx(","weak?'#ffe35c':'#fff','big');if(fx==='contre'?tir('contre'):fx&&(e===2?tirIm('ion')?.width:tir(HIT[e])))return\n  burst(...foeCenter(),ELEM[e].fx,charged?22:8)\n  spawnFx(")
rep(" flyer(arenaPt(slimX()+24,GY-28),foeCenter(),ELEM[e].fx,0,130,7)"," if(!RM.matches)flyer(arenaPt(slimX()+24,GY-28),foeCenter(),ELEM[e].fx,0,130,7)")
rep("await wait(130);hitFoe(e,dmg,false);hud();","await wait(130);hitFoe(e,dmg,false,'contre');hud();")
rep("  hitFoe(e,dmg,charged);if(charged&&","  hitFoe(e,dmg,charged,1);if(charged&&")
rep("await wait(Math.round((200+70+70+60+60+80+60*18)/ROBOT_SPD[4]));tone(80","await wait(Math.round((200+70+70+60+60+80+60*18)/ROBOT_SPD[4])-FLY);tirGo(e);await wait(FLY);tone(80")
rep("else{await wait(230);flyer(","else{await wait(230);if(!tirGo(e)&&!RM.matches)flyer(")
rep("if(u<0)continue\n const fw=f.im.width","if(u<0)continue\n if(f.tir){drawTir(c,f,now);continue}\n const fw=f.im.width")
rep(" if(now<view.shake)c.translate("," if(now<view.shake&&!RM.matches)c.translate(")
rep("Math.sin(v*18)*v*5","(RM.matches?0:Math.sin(v*18)*v*5)")
rep("son équipe l’attend là où il est tombé.</p>'","son équipe l’attend là où il est tombé.</p><p>Effets de tir Plasma, Cryo, Ion et de contre-attaque : pixelfx, © 2026 Patch et Hugo Duprez, licence MIT.</p>'")
open('template.html','w').write(t)
