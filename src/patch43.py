# Decks in three layers, with lights, dust and sparks (BIBLE-SF.md § 0.6 septdecies). Settings: src/ui_pont/N.json.
import json
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
def cut(a,z,b=''):
    global t
    assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

LUM={n:json.load(open(f'ui_pont/{n}.json')) for n in (1,2,3)}
cut("const FLICK=","\nconst deck=","const LUM="+json.dumps(LUM,separators=(',',':'))+"\nconst PLAN=(n,k)=>SP['pont/'+n+'-'+k]")
cut("function drawDeck(c,now){","const deckAt=","""// one layer 111 px high, its left edge at x on the screen
function layer(c,im,x){if(!im?.width)return;const a=Math.max(0,-x),w=Math.min(im.width-a,W0-Math.max(0,x));if(w>0)c.drawImage(im,a,0,w,111,x+a,OY+38,w,111)}
// far and near layers: x for a wall whose left edge is l
const farX=(q,l)=>OX-q.marge-Math.round((l+OX)*q.vitesse)
const noise=(a,b)=>{const v=Math.sin(a*127.1+b*311.7)*43758.5453;return v-Math.floor(v)}
function drawDeck(c,now){
 const n=deck.n,y=OY+38,d=Math.round(deck.door)
 if(!n){const q=DEC('porte-sas');if(d>0&&q?.width)c.drawImage(q,(d-1)*73,0,73,63,OX+72,y+27,73,63);return}
 const L=LUM[n],l=deckLeft();layer(c,PLAN(n,'lointain'),farX(L.plans.lointain,l));layer(c,PLAN(n,'mur'),-l)
 const f=PLAN(n,'lumieres'),t=now%L.boucle_ms
 if(!RM.matches&&f?.width)for(const z of L.zones){if(z.x+z.l<=l||z.x>=l+W0)continue;let u=t,i=0;while(i<z.ordre.length-1&&u>=z.ordre[i][1])u-=z.ordre[i++][1];const k=z.ordre[i][0];if(k>=0)c.drawImage(f,k*z.l,z.sy,z.l,z.h,z.x-l,y+z.y,z.l,z.h)}
 const q=PLAN(n,'porte');if(d>0&&q?.width)c.drawImage(q,(d-1)*73,0,73,63,L.porte.x-l,y+L.porte.y,73,63)
 if(RM.matches)return
 // dust: hangs in the room, so it goes by with the wall
 c.fillStyle='#d6ccb4';const W=W0+8;for(let i=0;i<L.poussieres;i++){const T=1900+1900*noise(i,1),s=now/T+noise(i,2),k=Math.floor(s),e=(s-k)*T/1000,x=noise(i,k+3)*W+2*Math.sin(now/640+i*2)-l;c.fillRect(Math.round((x%W+W)%W)-4,y+Math.min(80,Math.round(14+48*noise(k+5,i)+e*(2+3*noise(i,k+7)))),1,1)}
 for(const e of L.etincelles){const u=(t-e.ms)/1000,b=Math.floor(now/L.boucle_ms);if(u<0||u>=.8||e.x+24<l||e.x-24>l+W0)continue
  c.fillStyle=u<.16?'#fffff0':u<.4?'#ffc46e':'#d66e32'
  for(let j=0;j<14;j++){const r=k=>noise(j*7+k,b%997+e.x);if(u>=.4+.4*r(1))continue
   const vy=-45+52*r(2),h=(-vy+Math.sqrt(vy*vy+264*(93-e.y)))/132,v=Math.min(u,h);c.fillRect(Math.round(e.x-l+(60*r(3)-30)*v),y+Math.min(93,Math.round(e.y+vy*v+66*v*v)),1,1)}}}
// in front of the team and the enemy, behind every number and text
function drawNear(c){const n=deck.n;if(!n)return;c.save();c.setTransform(1,0,0,1,0,0);layer(c,PLAN(n,'premier-plan'),farX(LUM[n].plans.premier_plan,deckLeft()));c.restore()}
""")
P=" if(S.poison)txt('CORROSION '+S.poison,X,GY-72,'#a6ff7d',9,.5,'#2d2623')\n"
rep(P,"")
rep(" // moves left before the attack: fixed above"," drawNear(c)\n"+P+" // moves left before the attack: fixed above")
rep("foe.mods.forEach((k,i)=>blit(SP['mod/module-'+k],194,GY-46+16*i))","{const o=deck.n>1;foe.mods.forEach((k,i)=>blit(SP[(o?'lis':'mod')+'/module-'+k],194-o,GY-46-o+(o?18:16)*i))}")
open('template.html','w').write(t)
