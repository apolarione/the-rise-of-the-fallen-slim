/* ---------- save / restore ---------- */
const PIC={}
const picOf=n=>PIC[n]??=(n==='Braise'?fox:byName(n).pic)
const picUrl=n=>n==='Braise'?fox.toDataURL():byName(n).url
window.claude?.hot?.snapshot?.(()=>S&&!S.dead&&{S:{...S},foe:foe&&{name:foe.name,hp:foe.hp,count:foe.count,atk:foe.atk,life:foe.life,guard:foe.guard},g:grid.map(r=>r.map(o=>[o.t,o.sp,o.web|0]))})
function boot(d){sprReady.then(()=>boot2(d))}
function boot2(d){
 sizeAll();requestAnimationFrame(loop)
 if(d&&d.S&&d.S.p!=null&&d.g){
  S=d.S;S.coach??={};grid=d.g.map((row,r)=>row.map(([t,sp,w],c)=>Object.assign(cell(t),{sp,web:w,x:c,y:r})))
  if(findRuns().length||!findMove())fillFresh()
  if(S.camp){foe=null;return goCamp()}
  if(d.foe?.name&&byName(d.foe.name)){const m=byName(d.foe.name);foe={...m,hp:d.foe.hp,count:d.foe.count,atk:d.foe.atk,life:d.foe.life||m.life,guard:d.foe.guard};Object.assign(view,{sc:1,a:1,dx:0,dy:0})
   busy=false;hud();armHint();return}
 }
 if(G.run&&G.run.p!=null){S=G.run;S.coach??={};S.hp=Math.max(1,S.hp);fillFresh();if(S.camp)return goCamp();return enterRoom()}
 S={aff:inv.equip,p:1,r:0,room:0,poison:0,hp:100,max:100,allies:[],dex:[],met:[],camp:2};foe=null;fillFresh();hud()
 ;(G.tuto?prepare():intro().then(s=>{if(!s)return 1;G.tuto=1;G.garou=1;G.skip=1;save();return prepare()})).then(a=>newRun(a))
}
function intro(){if(SPR.logo)return new Promise(res=>{const m=$('modal');m.className='title';m.innerHTML='';const i=new Image();i.src=SPR.logo;i.className='logo';i.alt='The Rise of the Fallen Slim'
 const d=document.createElement('div');d.className='body';d.innerHTML='Un sorcier a changé Slim en petite gelée.<br>Pour retrouver sa forme, il doit gravir la <b>tour lunaire</b>…<br>mais un loup-garou garde l’entrée.'
 const b=document.createElement('button');b.className='primary';b.textContent='Commencer';b.onclick=()=>{m.close();tone(540);res(0)};const sk=document.createElement('button');sk.className='skipt';sk.textContent='Passer le tutoriel';sk.onclick=()=>{m.close();tone(540);res(1)};m.oncancel=e=>e.preventDefault();m.append(i,b,sk);m.showModal()})
 return panel('The Rise of the Fallen Slim','Un sorcier a changé Slim en petite gelée.<br>Pour retrouver sa forme, il doit gravir la <b>tour lunaire</b>…<br>mais un loup-garou garde l’entrée.',[['Commencer']],null,false,'parch')}
async function drink(){
 if(busy||G.potion<1||S.hp>=S.max)return
 busy=true;G.potion--;const n=Math.min(40,S.max-S.hp);S.hp+=n;S.poison=0
 view.slimHop=performance.now();float(slimX(),GY-48,'+'+n,'#7dffc6',1);burst(...slimCenter(),'#7dffc6',12);tone(600,.12);tone(900,.2,'triangle',.1,.1)
 save();hud();await wait(400);busy=false;hud()
}
function inventory(edit){
 return new Promise(res=>{
  const m=$('modal');m.className='frame';m.innerHTML=''
  const top=document.createElement('div');top.className='invtop'
  const pv=document.createElement('div');pv.className='pv'
  const h=document.createElement('h2');h.textContent=edit?'Préparation de l’ascension':'Inventaire'
  const body=document.createElement('div');body.className='body'
  body.innerHTML=edit?'Équipe un <b>cristal</b> : il colore Slim et renforce son élément de <b>50 %</b>.':'Le cristal ne se change qu’en bas de la tour.'
  const g=document.createElement('div');g.className='pick'
  let cur=edit?inv.equip:S.aff
  const draw=()=>{pv.replaceChildren(slimPreview(cur));const t2=document.createElement('span');t2.innerHTML='Slim · <b style="color:'+ELEM[cur].fx+'">'+ELEM[cur].name+' ×1,5</b>';pv.append(t2)
   g.replaceChildren(...[1,0,2,3].map(e=>{const b=document.createElement('button'),own=inv.crystals.includes(e),el=ELEM[e]
    b.className=(e===cur?'on ':'')+(own?'':'lock');b.disabled=!own||!edit&&e!==cur
    b.innerHTML='<img class="gem" src="'+(own?CRY_URL[e]:CRY_DARK[e])+'" alt=""><b>'+(own?cryName(e):'???')+'</b><span>'+(own?'<img src="'+ICON_URL[e]+'" alt=""> <i style="color:'+el.fx+'">'+el.name+' ×1,5</i>':'Capture un monstre lié à : '+el.name.toLowerCase())+'</span>'+(e===cur?'<em>Équipé</em>':'')
    b.onclick=()=>{if(!own||!edit)return;cur=e;inv.equip=e;saveInv();tone(700,.1);draw()};return b}))}
  draw();top.append(pv)
  const bag=document.createElement('div');bag.className='items'
  bag.innerHTML='<div class="it">'+img(COIN_URL,18)+'<span><b>'+G.gold+'</b> or</span></div><div class="it">'+img(starIcon.toDataURL(),18)+'<span><b>'+G.stars+'</b> étoiles</span></div>'+['torch','potion','elixir','egg','rare'].filter(k=>G[k]||k==='torch'||k==='potion').map(k=>'<div class="it'+(G[k]?'':' none')+'">'+img(ITEMS[k].url,20)+'<span><b>'+G[k]+'</b> '+(G[k]>1?ITEMS[k].short:ITEMS[k].short.replace(/s\b/g,''))+'</span></div>').join('')+
   G.incub.map(e=>{const left=e.until-Date.now();return '<div class="it wide">'+img(ITEMS[e.kind].url,20)+'<span>Couveuse : '+ITEMS[e.kind].name.toLowerCase()+' · '+(left>0?'éclot dans '+fmt(left):'<b style="color:#7dffc6">prêt à éclore au prochain feu</b>')+'</span></div>'}).join('')
  if(edit)m.append(h,top,body,g,bag)
  else{const p=document.createElement('button');p.innerHTML=img(ITEMS.potion.url,18)+' Boire une potion (+40 PV)';p.disabled=G.potion<1||S.hp>=S.max||!foe
   p.onclick=()=>{m.close();res(cur);drink()};m.append(h,top,bag,p,body,g)}
  const go=document.createElement('button');go.className='primary';go.textContent=edit?'Entrer dans la tour':'Retour au combat'
  go.onclick=()=>{m.close();tone(540);if(edit)tone(800,.15,'triangle',.1,.08);res(cur)};m.append(go)
  m.oncancel=e=>{if(edit)e.preventDefault();else res(cur)};m.showModal()
 })
}
function prepare(){if(!inv.crystals.includes(inv.equip))inv.equip=inv.crystals[0];return inventory(true)}
window.claude?.hot?.ready?window.claude.hot.ready(boot):boot(window.claude?.hot?.data)
</script>
</body></html>
