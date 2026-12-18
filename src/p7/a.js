/* ---------- tower of paliers ---------- */
const TIERS=[['Noctile','Spectrelune','Rat des égouts','Champiflo','Coffre vorace'],['Tisseuse','Gelée toxique','Gélipince','Feu follet','Spectrelune','Coffre vorace'],['Golem de cristal','Grimoire','Liche d’opale','Feu follet','Coffre vorace']]
const poolOf=p=>p<=3?TIERS[p-1]:M.filter(m=>m.name!=='Drake écarlate'&&!m.anim).map(m=>m.name)
const roomIdx=(p,r)=>((p-1)%3)*3+r
const tierText=m=>{if(m.anim)return 'Tutoriel';if(m.name==='Drake écarlate')return 'Gardien · palier 3';const i=TIERS.findIndex(t=>t.includes(m.name));return 'Palier '+(i+1)}
const scaleOf=p=>({life:1+.35*(p-1),atk:1+.18*(p-1)})
function tower(){
 const k=S.room,fl=FLOORS[(S.p-1)%3],g=$('tower').getContext('2d')
 $('stage').innerHTML=!S.p?'Tutoriel<small>Le parvis</small>':'Palier '+S.p+(S.camp?'':' · '+(S.r+1)+'/3')+'<small>'+(S.camp?'Feu de camp':ROOMS[k].name)+'</small>'
 g.clearRect(0,0,40,44);const box=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)}
 for(const[x,y,w]of[[4,7,5],[23,7,5],[10,1,12]]){for(let i=0;i<8;i++){const q=Math.floor(i*w/14);box(x+Math.floor(w/2)-q,y+i,q*2+1,1,'#8861c7');box(x+Math.floor(w/2),y+i,q+1,1,'#41296d')}box(x+Math.floor(w/2),y,1,2,'#ffdc7f')}
 box(9,8,15,32,'#413658')
 for(let j=0;j<3;j++){const y=10+j*10,on=j===2-S.r,lit=on?'#ffeaa0':'#9885bb'
  box(4,y,25,10,'#100d24');box(5,y+1,23,8,on?'#ae5924':'#3e3459');box(4,y,25,1,lit);box(4,y+9,25,1,lit)
  for(const x of[6,12,19,25]){box(x,y+3,2,5,on?'#ffcd57':'#16142f');box(x,y+4,1,3,on?'#fffad1':'#8781c6')}
  if(on)for(let i=0;i<6;i++)box(30+i,y+5-i,1,i*2+1,'#ffd966')}
 box(1,30,31,1,'#d7c7ed');box(2,40,29,2,'#60517b')
}
function plans(){
 const top=Math.max(G.best,S.p)+1,rows=[]
 for(let p=top;p>=Math.max(1,top-3);p--){
  const st=G.stranded.find(s=>s.p===p)
  rows.push('<section class="plan"><strong>Palier '+p+(p>G.best&&p!==S.p?' · inexploré':'')+'</strong>'+(st?' <span style="color:#7dffc6">⚑ '+st.allies.map(a=>a.name).join(', ')+' t’attend'+(st.allies.length>1?'ent':'')+'</span>':'')+'<div>'+[0,1,2].map(j=>{const R=ROOMS[roomIdx(p,j)],here=p===S.p&&j===S.r&&!S.camp,done=p<S.p||p===S.p&&(j<S.r||S.camp)
   return '<div class="space'+(here?' current':'')+(p>S.p?' off':'')+'"><img alt="" src="'+R.src+'"><em>'+(here?'◆ Ici':done?'✓':j===2?'Gardien':j+1)+'</em><b>'+R.name+'</b></div>'}).join('')+'</div></section>')}
 return '<div style="font-size:13px;color:#ddd5fa">Record : <b>palier '+G.best+'</b><br>Chaque palier : 3 salles, puis un gardien. Plus haut = monstres plus forts, butin plus gros.</div>'+rows.join('')
}
$('map').onclick=()=>{if(!busy)panel('La tour lunaire',plans(),[['Retour au combat']],null,true)}

/* ---------- HUD ---------- */
let starIcon=outline(star,'#5a3300'),coinIcon=outline(coin,'#3a2205')
const cv=src=>{const c=document.createElement('canvas');c.width=src.width;c.height=src.height;c.getContext('2d').drawImage(src,0,0);return c}
function hud(){
 const life=Math.max(0,S.hp),camp=S.camp||!foe
 {const q=$('quaff');if(q){const on=G.potion>0&&!!foe&&!S.camp&&S.p>0;q.hidden=!on;if(on){q.innerHTML='<img src="'+ITEMS.potion.url+'" alt="">×'+G.potion;q.disabled=S.hp>=S.max;q.title='Boire une potion (+40 PV)'}q.onclick=()=>drink()}}
 $('sname').innerHTML='Slim <img src="'+ICON_URL[S.aff]+'" alt="" style="width:13px;vertical-align:-2px;image-rendering:pixelated"> <span style="color:'+ELEM[S.aff].fx+'">×1,5</span>';$('hp').innerHTML=life+' / '+S.max+' PV'+(S.poison?' <span style="color:#a6ff7d">· poison '+S.poison+'</span>':'');$('life').style.width=100*life/S.max+'%'
 const ci=cv(coinIcon);ci.className='coin'
 const gv=document.createElement('span');gv.id='goldv';gv.textContent=coinsFlying&&goldShown!=null?goldShown:G.gold
 if(!coinsFlying)goldShown=null
 $('stars').replaceChildren(cv(starIcon),document.createTextNode(G.stars),ci,gv)
 $('arena').classList.toggle('danger',!camp&&S.hp>0&&S.hp/S.max<.3)
 tower();$('room').innerHTML=''
 orb('team','Équipe',167,ORBI[3]||sigils[0]);if(!camp)orb('book','Bestiaire',36,sigils[3])
 const cap=$('capture');let bd=cap.querySelector('.badge')
 if(camp&&S.camp!==1){$('ename').textContent='';$('ehp').textContent='';$('tip').innerHTML='';$('intent').innerHTML='';orb('weak','Faiblesse',204,RUNES[1]);orb('capture','Capturer',272,sigils[1]);orb('book','Bestiaire',36,sigils[3]);return}
 if(camp){
  $('ename').textContent='Feu de camp';$('ehp').textContent='zone sûre';$('elife').style.width='0%'
  orb('weak','Couveuse',24,ORBI[1]||eggS);orb('capture','Marchand',44,ORBI[0]||coin);orb('book','Repartir',150,ORBI[2]||ARROW)
  cap.querySelector('.badge')?.remove();const rdy=G.incub.filter(e=>e.until<=Date.now()).length
  let wb=$('weak').querySelector('.badge');if(rdy&&!wb){wb=document.createElement('span');wb.className='badge';$('weak').append(wb)}if(wb)rdy?wb.textContent='Prêt !':wb.remove()
  $('tip').innerHTML='Touche le <b>marchand</b> ou le <b>feu</b>';$('intent').innerHTML='';cap.disabled=false;cap.classList.remove('ready');$('weak').disabled=false;$('book').disabled=false;return}
 $('weak').querySelector('.badge')?.remove()
 const fr=foe.hp/foe.life
 $('ename').innerHTML=(dex.includes(foe.name)?'<span style="color:#ffd970">★</span> ':'')+(foe.guard?'<span style="color:#ff9a6b">♛</span> ':'')+foe.name;$('ehp').textContent=Math.max(0,foe.hp)+' / '+foe.life+' PV'
 $('elife').style.width=100*Math.max(0,fr)+'%';$('elife').classList.toggle('zone',fr>0&&fr<=.35)
 orb('weak','Faiblesse',[5,204,258,120][foe.weak],RUNES[foe.weak]);orb('capture','Capturer',272,sigils[1])
 $('team').title='Équipe · Garou + '+S.allies.length+' allié(s)';$('weak').title='Faiblesse · '+ELEM[foe.weak].name
 const w=ELEM[foe.weak]
 $('tip').innerHTML='Faiblesse <img src="'+ICON_URL[foe.weak]+'" alt=""><b style="color:'+w.fx+'">'+w.name+' ×2</b><i class="i">i</i>'
 $('intent').innerHTML=foe.hp>0?'Attaque dans <b class="'+(foe.count<=1?'now':'')+'">'+foe.count+'</b>':'K.O.'
 const can=!busy&&G.stars>0&&foe.hp>0,p=Math.round(chance()*100)
 cap.disabled=!can;cap.classList.toggle('ready',can&&p>=60)
 bd=cap.querySelector('.badge');if(!bd){bd=document.createElement('span');bd.className='badge';cap.append(bd)}
 bd.textContent=G.stars?p+' %':'0 ★';cap.title='Capturer · chance '+p+' %'
}
const ARROW=sprite('...1.../..111../.11111./1111111/..111../..111../..111..',['','#fff7cd'])
function float(x,y,text,color,big){floaters.push({x,y,text,color,big,t0:performance.now()})}
function bumpStars(){const s=$('stars');s.classList.remove('bump');void s.offsetWidth;s.classList.add('bump')}

