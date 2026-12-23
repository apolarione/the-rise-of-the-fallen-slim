# Patch 28: test cube instead of the usual enemies (BIBLE-SF.md § 0.6 quater),
# CRT tutorial screens and light metal dialogs (§ 0.6).
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:110]);t=t.replace(a,b)
def cut(a,z,b):
  global t;assert t.count(a)==1,(t.count(a),a[:110]);i=t.index(a);j=t.index(z,i+len(a));t=t[:i]+b+t[j:]

# ---------- test cube: one switch, display only (ids and old images are kept)
rep("let dex=[];try{","""const FOE_TEST=1 // 0 brings the usual enemies back
const CUBE='CUBE - TEST',isCube=m=>!!(FOE_TEST&&m&&m.name!=='Cerbère'&&m.name!=='Drake-X'),CUBED=FOE_TEST?M.filter(isCube).map(m=>m.name):[]
const cubeTxt=s=>typeof s==='string'?CUBED.reduce((x,n)=>x.split(n).join(CUBE),s):s
for(const m of M)if(isCube(m)){m.ab='none';m.fly=1}
let dex=[];try{""")
rep("const k=SHEET[m.name];if(!k","const k=isCube(m)?'cube_test':SHEET[m.name];if(!k")
rep("foe.known=dex.includes(foe.name)?1:0","foe.known=!isCube(foe)&&dex.includes(foe.name)?1:0")
rep("guard?'Gardien !':dex.includes(foe.name)?foe.name:'Nouveau !'","guard?'Gardien !':isCube(foe)?CUBE:dex.includes(foe.name)?foe.name:'Nouveau !'")
rep("let n=f.name.toUpperCase()","let n=cubeTxt(f.name).toUpperCase()")
rep("h.textContent=title;const d=","h.textContent=cubeTxt(title);const d=")
rep("d.innerHTML=body;m.append(h,d)","d.innerHTML=cubeTxt(body);m.append(h,d)")
rep("buttons.forEach(([label,off],i)=>{","buttons.forEach(([label,off],i)=>{label=cubeTxt(label);")
i=t.index("const ABN={")+len("const ABN={");t=t[:i]+"none:'',"+t[i:]
i=t.index("const AB={")+len("const AB={");t=t[:i]+"none:'Aucune capacité spéciale.',"+t[i:]

# ---------- CRT tutorial screens
cut("function coach(html,step){","\ndocument.body.appendChild($('coachbg'))","""let coachAfter=null,crtRun=0
// screen: {h title, p text, anim:[[sheet row, big label, text]], swipe, after}
function crt(o){return'<h1>'+o.h+'</h1>'+(o.p?'<p>'+o.p+'</p>':'')+(o.anim||[]).map(([row,g,p,sw])=>'<div class="row"><div class="scene"><canvas data-row="'+row+'" width="64" height="64"></canvas></div><div class="g">'+(sw?'<i></i>':'')+g+(sw?'<i class="r"></i>':'')+'</div><p>'+p+'</p></div>').join('')+(o.end?'<p>'+o.end+'</p>':'')}
function coach(o,step){const c=$('coach'),bg=$('coachbg');if(!o){const f=c.classList.contains('show')&&coachAfter;c.classList.remove('show');bg.classList.remove('show');coachAfter=null;crtRun++;if(f)f();return}
 if(step&&S.coach[step])return;if(step)S.coach[step]=1
 c.innerHTML=typeof o==='string'?'<p>'+cubeTxt(o)+'</p>':crt(o);coachAfter=o.after||null
 if(!bg.querySelector('.ok'))bg.insertAdjacentHTML('beforeend','<button class="ok">Compris</button>')
 c.classList.add('show');bg.classList.remove('show');void bg.offsetWidth;bg.classList.add('show')
 const run=++crtRun,sh=robotSheet(S?.aff??1);if(sh)c.querySelectorAll('canvas[data-row]').forEach(cv=>{const g=cv.getContext('2d'),row=+cv.dataset.row,d=ROBOT_D[row];let i=0
  const f=()=>{if(run!==crtRun)return;g.clearRect(0,0,64,64);g.drawImage(sh,i*SW,row*SH,SW,SH,0,0,64,64);const last=i===d.length-1;setTimeout(f,(row===5?1:1)*d[i]+(last?700:0));i=(i+1)%d.length};f()})}""")
rep("$('coachbg').onclick=e=>{if(e.target.classList.contains('skip')){G.skip=1;save()}coach()}","$('coachbg').onclick=e=>{const k=e.target.classList;if(k.contains('skip')){G.skip=1;save()}else if(!k.contains('ok'))return;coach()}")
rep("coach('Cerbère est <b>blindé</b> : seul le <b>cryo</b> le blesse vraiment.<p>Le tir prend la couleur <b>la plus présente</b> dans la jauge : aligne surtout du cryo.</p>',1);hintMove=findMoveOf(1)||findMove();hintAt=performance.now()","coach({h:'FAIBLESSE',p:'Cerbère craint le <b>cryo</b>.',end:'Le tir prend la couleur <b>la plus présente</b> dans la jauge : aligne surtout des orbes <b>cryo</b>.',after(){hintMove=findMoveOf(1)||findMove();hintAt=performance.now()}},1)")
rep("coach('La <b>Puissance</b> monte !<p><b>TIR</b>, appui court : 1 cran.<br>Appui <b>maintenu</b> : toute la jauge, bien plus fort.</p>',2)","coach({h:'TIR',p:'La <b>Puissance</b> est chargée.',anim:[[1,'APPUI COURT','Tir simple : <b>1 cran</b>'],[4,'MAINTIENS','Tir chargé : <b>toute la jauge</b>, bien plus fort']],after(){view.hl={k:'fire',t1:performance.now()+4000}}},2)")
rep("coach('Touche <b>Scan</b> pour découvrir la <b>faiblesse</b> de Cerbère.',4)","coach({h:'SCAN',anim:[[5,'TOUCHE SCAN','Il révèle la <b>faiblesse</b> de l’ennemi.']],after(){view.hl={k:'scan',t1:performance.now()+8000}}},4)")
cut("coach('<b>L’ennemi attaque !</b>",");await coachGone()","coach({h:'ATTAQUE',p:'Agis quand le cadre <b>touche le bouton</b>.',anim:[[6,'ESQUIVE','Glisse, gauche ou droite : <b>0 dégât</b>',1],[7,'BLOQUER','Un appui : <b>dégâts divisés par 2</b>']],end:'Un seul essai par coup.'}")
rep("coach('Pas encore ! Affaiblis-le d’abord…')","coach({h:'PAS ENCORE',p:'Affaiblis-le d’abord, puis <b>pirate-le</b>.'})")
rep("coach('Fais glisser un orbe pour en aligner <b>3</b> :<br>ils chargent la <b>Puissance</b> de Pod.',3)","coach({h:'ORBES',p:'Fais glisser un orbe pour en aligner <b>3</b>.',end:'Ils chargent la <b>Puissance</b> de Pod.',after(){hintMove=findMoveOf(1)||findMove();hintAt=performance.now()}},3)")
rep("$('scan').onclick=scan\n","$('scan').onclick=()=>{view.hl=null;scan()}\n")
i=t.index('</style>',t.index('@font-face{font-family:PodTitre'));t=t[:i]+"""/* CRT tutorial */
#coachbg{background:radial-gradient(ellipse at 50% 45%,#0a1a2c,#050b14 70%,#02050a);flex-direction:column;gap:24px;padding:max(24px,env(safe-area-inset-top)) 20px max(24px,env(safe-area-inset-bottom));overflow:hidden;transition:none;color:#4db8ff;text-shadow:0 0 6px #1e90ff,0 0 16px #0a5cff88}
#coachbg.show{animation:crtOn .35s ease-out}
#coachbg:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(#0000 0 2px,#0006 2px 4px);pointer-events:none;z-index:3}
#coachbg:after{content:"";position:absolute;left:0;right:0;top:-240px;bottom:0;background:repeating-linear-gradient(#0000 0 150px,#4db8ff14 200px,#8fd4ff26 236px,#0000 240px);pointer-events:none;z-index:4;animation:crtBand 5s linear infinite}
#coachbg:not(.show):after{animation:none}
@keyframes crtBand{to{transform:translateY(240px)}}@keyframes crtOn{0%{transform:scaleY(.01);filter:brightness(4)}60%{transform:scaleY(1);filter:brightness(1.8)}}
#coach{width:min(100%,440px);padding:0;border:0;border-image:none;color:inherit;font:18px/1.45 PodTexte,monospace;filter:none;transform:none;transition:none;display:flex;flex-direction:column;align-items:center;gap:24px;image-rendering:auto}
#coach p{margin:0}#coach h1{margin:0;font:25px/1.2 PodTitre,PodTexte,monospace;color:#9adcff}#coach b{color:#c4ebff;font-weight:400}#coach .row{display:flex;flex-direction:column;align-items:center;gap:8px}
#coach .scene{width:192px;height:170px;overflow:hidden}#coach canvas{width:192px;height:192px;margin-top:-14px;image-rendering:pixelated}
#coach .g{font:20px/1.2 PodTitre,monospace;color:#c4ebff}#coach .g i{display:inline-block;border:10px solid #0000;border-right-color:#c4ebff;border-left:0;margin-right:12px;vertical-align:-1px;animation:crtSl 1s steps(4) infinite}#coach .g .r{border:10px solid #0000;border-left-color:#c4ebff;border-right:0;margin:0 0 0 12px;animation-direction:reverse}@keyframes crtSl{from{transform:translateX(6px)}to{transform:translateX(-6px)}}
#coach a.skip{font:18px PodTexte,monospace;color:#4db8ff;padding:8px}
#coachbg button.ok{position:relative;inset:auto;margin:0;min-width:0;font:20px/1 PodTitre,monospace!important;letter-spacing:0;color:#c4ebff;background:#0a2a48;border:2px solid #4db8ff;border-radius:0;padding:16px 32px;min-height:48px;box-shadow:0 0 14px #1e90ff88;text-shadow:inherit}
@media(max-height:800px){#coach .scene{width:128px;height:116px}#coach canvas{width:128px;height:128px;margin-top:-8px}#coachbg,#coach{gap:14px}}
@media(max-height:600px){#coach .scene{width:64px;height:58px}#coach canvas{width:64px;height:64px;margin-top:-4px}#coachbg,#coach{gap:8px}#coach .row{gap:4px}#coachbg{padding:10px 16px}#coachbg button.ok{padding:12px 28px}}
@media(max-height:600px) and (orientation:landscape){#coach{width:min(100%,700px);flex-flow:row wrap;justify-content:center;gap:8px 24px}#coach h1,#coach>p{width:100%}#coach .row{width:calc(50% - 12px)}}
@media(prefers-reduced-motion:reduce){#coachbg.show,#coachbg:after,#coach .g i{animation:none}}
/* light metal dialogs */
dialog,dialog.frame,dialog.parch,dialog.parch.tall{background:#c6bfb4;border:3px solid #2d2623;border-image:none;border-radius:0;padding:16px 14px;color:#2d2623;filter:none;box-shadow:inset 2px 2px #ece4d6,inset -2px -2px #89817a,0 6px 0 #2d262366;max-height:min(92dvh,760px);overflow:auto;-webkit-font-smoothing:none}
dialog::backdrop{background:#2d2623b0;backdrop-filter:none}
dialog h2,dialog.parch h2{font:20px/1.25 PodTitre,PodTexte,monospace;color:#2d2623;letter-spacing:0;text-transform:none}
dialog .body,dialog.parch .body{font:18px/1.3 PodTexte,monospace;color:#2d2623}
dialog b,dialog.parch b{color:#057894;font-weight:400}dialog p{margin:0 0 10px}
dialog small,dialog .shop small,dialog .nest small,dialog .dx span,dialog .pick span,dialog .it{font:18px/1.15 PodTexte,monospace;color:#57504b}
dialog [style*="color"],dialog.parch [style*="color"]{filter:brightness(.5) saturate(1.7)}
dialog .purse,dialog .say,.camp h3,dialog>h3,.shop .pr{color:#57504b;font:18px/1.2 PodTexte,monospace}dialog .shop .pr{color:#8a431c}
dialog button,dialog.parch button{font:18px/1.15 PodTexte,monospace;letter-spacing:0;text-transform:none;color:#fff4de;background:#2d2623;border:2px solid #2d2623;border-image:none;border-radius:0;box-shadow:none;text-shadow:none;padding:12px 10px;min-height:46px}
dialog button.primary,dialog.parch button.primary,dialog.frame button.primary{color:#2d2623;background:#09cee9;border:2px solid #2d2623;border-image:none;box-shadow:inset 0 3px #86ffff,inset 0 -3px #057894}
dialog button:active{background:#57504b}dialog button.primary:active{background:#86ffff}
dialog button small{color:#c6bfb4}dialog button b{color:#86ffff}dialog button.primary b,dialog button.primary small{color:#2d2623}
dialog .dx,dialog.parch .dx,dialog .it,dialog .pick button{background:#ece4d6;border:2px solid #89817a;border-radius:0;color:#2d2623;box-shadow:none}
dialog.parch .dx b,dialog .it b,dialog .pick button b{color:#2d2623;font-weight:400}dialog .pick button.on{border-color:#057894;background:#d5f7fb}
dialog .dx,dialog.parch .dx{min-width:0;overflow:hidden}dialog .dx span,dialog.parch .dx span{font:18px/1.05 PodTexte,monospace;color:#57504b}dialog .dx b,dialog.parch .dx b{font:18px/1.05 PodTexte,monospace}dialog .dexgrid{grid-template-columns:repeat(3,minmax(0,1fr))}
dialog .shop button,dialog .nest button{background:#ece4d6;color:#2d2623;border-color:#89817a}dialog .shop button b,dialog .nest button b{color:#057894}dialog .shop button small,dialog .nest button small{color:#57504b}dialog .shop button:active,dialog .nest button:active{background:#d5f7fb}
dialog .shop span,dialog .nest span{font-family:PodTexte,monospace}dialog .pv{font:18px/1.2 PodTexte,monospace}dialog .pv span{font:18px/1.2 PodTexte,monospace}
@media(max-width:380px){dialog h2,dialog.parch h2{font-size:15px}}
dialog .plan strong,dialog.parch .plan strong{color:#2d2623}dialog .plan b,dialog.parch .plan b{filter:none;color:#fff4de}
dialog.title{background:none;border:0;box-shadow:none;color:#fff4de;overflow:visible}dialog.title .body{color:#fff4de;font:18px/1.35 PodTexte,monospace;text-shadow:none}dialog.title .body b{color:#86ffff}dialog.title::backdrop{background:radial-gradient(#57504b,#2d2623)}
"""+t[i:]
open('template.html','w').write(t);print('ok28')
