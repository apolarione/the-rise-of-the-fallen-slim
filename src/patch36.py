# Pod always moves from left to right along a deck (BIBLE-SF.md § 0.6 quaterdecies).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)
def cut(a,z,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:120]);i=t.index(a);j=t.index(z,i);t=t[:i]+b+t[j:]

rep("ROOM_X={1:[230,850,400],2:[620,860,300],3:[180,450,740]}","ROOM_X={1:[120,270,420],2:[260,570,880],3:[180,480,780]}")
# go: the team is moving. to, k: end of the scroll, so that the next enemy comes along with the picture
rep("in:0,dark:0,skip:0})}","in:0,dark:0,skip:0,go:0,to:null,k:0})}")
rep("foeX=()=>168,","foeX=()=>168+(deck.to!==null&&deck.k?Math.round((deck.to-deckLeft())*deck.k):0),")
rep("dark:0,skip:0}\n","dark:0,skip:0,go:0,to:null,k:0}\n")
cut("// Pod walks to the door of the deck, goes in","const BSH=","""const deckAt=l=>l+108+OX // middle of the view for a left edge
const deckGo=(to,ms,e=E.io,d=0)=>tween(deck,to,deck.skip?1:ms,e,deck.skip?0:d)
// a tap shortens the walk
async function deckWalk(f){
 const fast=()=>{deck.skip=1;for(const w of tweens)if(w.o===deck){w.dur=1;w.t0=Math.min(w.t0,performance.now())}}
 addEventListener('pointerdown',fast,true)
 try{await f()}finally{removeEventListener('pointerdown',fast,true);deck.go=0}}
// end of a deck: the door when it is on the right (airlock, decks 1 and 3), else the right edge
async function leaveDeck(){
 if(foe?.boss&&view.a>0)await tween(view,{a:0},250,E.lin)
 if(RM.matches)return
 await deckWalk(async()=>{
  const a=deckLeft();deck.go=1
  if(deck.n===2){deck.cx=deckAt(a);await Promise.all([deckGo({cx:deckAt(1102-W0),px:W0-OX+30},950,E.in),deckGo({dark:1},240,E.lin,710)]);return}
  let x=108
  // start from the clamped middle, or the picture would wait before moving
  if(deck.n){const b=Math.max(0,Math.min(1102-W0,DOOR_X[deck.n]-108-OX)),far=b-a;x=DOOR_X[deck.n]-b-OX;deck.cx=deckAt(a);if(far>4)await deckGo({cx:deckAt(b)},Math.max(350,Math.min(900,far*1.4)))}
  tone(180,.25,'sawtooth',.03);tone(90,.3,'square',.03,.05)
  await Promise.all([deckGo({door:9},340,E.lin),deckGo({px:x-slimX()},420,E.io,60)])
  deck.go=0;await deckGo({in:1},300,E.lin)
  tone(120,.2,'square',.04,.12);await Promise.all([deckGo({door:0},240,E.lin),deckGo({dark:1},160,E.lin,140)])
 })}
// walk: next room of the same deck, from the left edge "from". arrive: first room of a deck
function comeIn(mode,from){
 const to=deckLeft(),end=deck.cx,l=mode==='walk'?from:0,d=to-l,door=mode!=='walk'&&deck.n===2
 deck.cx=deckAt(l);deck.to=to;deck.k=d>=60?Math.max(1,(W0-OX+34-168)/d):0
 if(mode!=='walk'){deck.dark=1;deck.px=-(slimX()+OX+40)}
 if(door){deck.door=9;deck.in=1;deck.px=DOOR_X[2]-OX-slimX()}
 return deckWalk(async()=>{
  if(door){await deckGo({dark:0},200,E.lin);await deckGo({in:0},320,E.lin);tone(120,.2,'square',.04,.1);deckGo({door:0},260,E.lin,120)}
  else if(deck.dark)deckGo({dark:0},260,E.lin)
  deck.go=1;await deckGo({cx:deckAt(to),px:0},1000)
  deck.to=null;deck.cx=end})}
""")
rep("function robotFrame(now){\n","function robotFrame(now){\n if(deck.go)return[5+Math.floor(now/80)%6,8]\n")
rep("Math.round(Math.sin(now/180+i))","Math.round(Math.sin(now/(deck.go?80:180)+i)*(deck.go?2:1))")
rep("&&view.sc>.9&&!S.camp)","&&view.sc>.9&&!S.camp&&deck.to===null)")

# ---- rooms
rep("async function enterRoom(){\n","async function enterRoom(mode){\n const from=deckLeft()\n")
rep(" setDeck(S.p,S.r);view.bs=null\n if(!RM.matches){"," setDeck(S.p,S.r);view.bs=null;const come=mode&&S.p&&!RM.matches?comeIn(mode,from):null,along=come&&deck.k>0\n if(!come&&!RM.matches){")
rep("ball=null;Object.assign(view,foe.boss?","ball=null;Object.assign(view,along?{sc:1,a:1,dx:0,dy:0}:foe.boss?")
rep(" if(foe.boss){await tween(view,{dy:0}"," if(along){await come;if(bossIs(1))banner('Détruis-le avant son réveil !')}\n else if(foe.boss){await tween(view,{dy:0}")
rep(" else await tween(view,{sc:1,a:1,dx:0},450,E.back)\n"," else await Promise.all([come,tween(view,{sc:1,a:1,dx:0},450,E.back,come?450:0)])\n")
rep("const next=async()=>{if(S.p&&S.r<2)S.r++;else{S.p++;S.r=0}save();await throughDoor();return enterRoom()}","const next=async()=>{const walk=S.p&&S.r<2;if(walk)S.r++;else{S.p++;S.r=0}save();if(!walk)await leaveDeck();return enterRoom(walk?'walk':'arrive')}")
rep("S.p++;S.r=0;fillFresh();enterRoom()}","S.p++;S.r=0;fillFresh();enterRoom('arrive')}")
rep("G.started=1;fillFresh();enterRoom()","G.started=1;fillFresh();enterRoom('arrive')")
open('template.html','w').write(t)
