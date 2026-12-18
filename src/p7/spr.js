/* ---------- generated sprite assets ---------- */
const SPR=__SPR__,SP={},ORBI=[]
let COIN_FR=[],HEART_URL='',FIRE_URL=''
const frameOf=(im,i,n,rows=1,row=0)=>{const fw=im.width/n,fh=im.height/rows,c=document.createElement('canvas');c.width=fw;c.height=fh;c.getContext('2d').drawImage(im,i*fw,row*fh,fw,fh,0,0,fw,fh);return c}
const SHEET={'Noctile':'noctile','Spectrelune':'spectrelune','Tisseuse':'tisseuse','Champiflo':'champiflo','Coffre vorace':'coffre_vorace','Golem de cristal':'golem_de_cristal','Rat des égouts':'rat_des_egouts','Gelée toxique':'gelee_toxique','Gélipince':'gelipince','Liche d’opale':'liche_d_opale','Feu follet':'feu_follet','Grimoire':'grimoire','Drake écarlate':'drake_ecarlate','Garou':'garou'}
const SCALE={'Golem de cristal':.95,'Liche d’opale':.95,'Drake écarlate':.8,'Garou':1.5}
const sprReady=new Promise(res=>{const names=Object.keys(SPR);let left=names.length;if(!left)return res()
 names.forEach(n=>{const im=new Image();im.onload=im.onerror=()=>{if(!--left)res()};im.src=SPR[n];SP[n]=im})}).then(applySprites)
function applySprites(){
 for(const m of M){const k=SHEET[m.name];if(!k||!SP[k]?.width)continue
  m.sheet=SP[k];m.hitPic=SP[k+'_hit'];m.fw=m.sheet.width/6;m.fh=m.sheet.height/2
  m.pic=frameOf(m.sheet,0,6,2,0);m.s=SCALE[m.name]||1
  m.white=silhouette(m.pic,'#fff');m.url=m.pic.toDataURL();m.dark=silhouette(m.pic,'#06040f').toDataURL()}
 const can=im=>frameOf(im,0,1)
 if(SP.torch_32?.width)ITEMS.torch.pic=frameOf(SP.torch_32,0,4);else if(SP.torch?.width)ITEMS.torch.pic=frameOf(SP.torch,0,4)
 if(SP.potion?.width)ITEMS.potion.pic=can(SP.potion)
 if(SP.life_elixir?.width)ITEMS.elixir.pic=can(SP.life_elixir)
 if(SP.egg_common?.width)ITEMS.egg.pic=can(SP.egg_common)
 if(SP.egg_rare?.width)ITEMS.rare.pic=can(SP.egg_rare)
 if(SP.capture_star?.width){star.width=16;star.height=16;star.getContext('2d').drawImage(SP.capture_star,0,0,16,16,0,0,16,16);starIcon=frameOf(SP.capture_star,0,4)}
 for(const k in ITEMS)ITEMS[k].url=(k==='stars'?starIcon:ITEMS[k].pic).toDataURL()
 if(SP.garou_flee?.width){const c=document.createElement('canvas');c.width=64;c.height=30;c.getContext('2d').drawImage(SP.garou_flee,0,32,64,30,0,0,64,30);SP.flee_pic=c}
 HEART_URL=sprite('.11.11./1331221/1322221/1222221/.12221./..121../...1...',['','#5a0c24','#ff4d6d','#ffc2cf']).toDataURL()
 if(SP.campfire?.width)FIRE_URL=frameOf(SP.campfire,2,6).toDataURL()
 {const H=img(HEART_URL,12),F=img(FIRE_URL||'',14)
  ITEMS.torch.desc='Allume un<br>'+F+' feu de camp';ITEMS.potion.desc='+40 '+H+' PV pour Slim<br>en combat';ITEMS.elixir.desc='Sauve un monstre<br>de la mort';ITEMS.egg.desc='Éclot en 1 h<br>au-dessus du '+F+' feu';ITEMS.rare.desc='Éclot en 3 h<br>monstre puissant';ITEMS['stars'].desc='Pour capturer'}
 if(SPR.torch_anim)ITEMS.torch.url=SPR.torch_anim
 if(SP.coin?.width){COIN_FR=[...Array(8)].map((_,i)=>frameOf(SP.coin,i,8));coinIcon=COIN_FR[0];COIN_URL=coinIcon.toDataURL()}
 ;['crystal_fire','crystal_ice','crystal_thunder','crystal_plant'].forEach((n,i)=>{if(!SP[n]?.width)return;const c=can(SP[n]);CRYSTALS[i]=c;CRY_URL[i]=c.toDataURL();CRY_DARK[i]=silhouette(c,'#0b0818').toDataURL()})
 if(SP.orb_icons?.width)for(let i=0;i<4;i++)ORBI[i]=frameOf(SP.orb_icons,i,4)
 const R=document.documentElement.style,u=n=>'url('+SPR[n]+')'
 if(SPR.frame_9slice)R.setProperty('--frame',u('frame_9slice'))
 if(SPR.parchment_tall)R.setProperty('--parch-tall',u('parchment_tall'))
 if(SPR.coach_bubble)R.setProperty('--coach',u('coach_bubble'))
 if(SPR.parchment_9slice)R.setProperty('--parch',u('parchment_9slice'))
 for(const n of['button_wax','button_wax_pressed','button_jade','button_jade_pressed'])if(SPR[n])R.setProperty('--'+n.replace(/_/g,'-'),u(n))
}
function spawnFx(name,frames,x,y,size,dur=380){if(SP[name]?.width)arenaFx.push({im:SP[name],frames,x,y,size,dur,t0:performance.now()})}
const arenaFx=[]
function drawArenaFx(c,now){for(let i=arenaFx.length;i--;){const f=arenaFx[i],u=(now-f.t0)/f.dur;if(u>=1){arenaFx.splice(i,1);continue}if(u<0)continue
 const fw=f.im.width/f.frames,fh=f.im.height,j=Math.floor(u*f.frames),h=f.size*fh/fw;c.drawImage(f.im,j*fw,0,fw,fh,f.x-f.size/2,f.y-h/2,f.size,h)}}


const starAt=now=>SP.capture_star_32?.width?[SP.capture_star_32,(Math.floor(now/80)%4)*32,0,32,32]:null
const eggFrame=(e,now)=>{if(!SP.egg_hatch?.width||e.kind!=='egg')return null;const p=1-(e.until-Date.now())/HATCH[e.kind];return p>=1?3:p>.66?2:p>.33?1:0}
function hatchAnim(cv,done){const g=cv.getContext('2d'),t0=performance.now();g.imageSmoothingEnabled=false
 const st=now=>{const u=(now-t0)/1400,i=Math.min(5,Math.floor(u*6)),w=i<4?Math.sin(now/45)*.18*(i/3):0
  g.clearRect(0,0,96,96);g.save();g.translate(48,88);g.rotate(w);g.drawImage(SP.egg_hatch,i*32,0,32,32,-48,-96,96,96);g.restore()
  if(u<1.25)requestAnimationFrame(st);else done()};requestAnimationFrame(st)}
