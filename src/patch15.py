t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)
# --- tips: full-screen dim + centered bubble
rep('<div id="banner"></div><div id="coach"></div>','<div id="banner"></div><div id="coachbg"><div id="coach"></div></div>')
rep("#coach{position:absolute;left:3%;right:38%;top:44px;z-index:3;","#coachbg{position:fixed;inset:0;z-index:40;background:#05030dd0;display:flex;align-items:center;justify-content:center;padding:20px;opacity:0;pointer-events:none;transition:opacity .25s}#coachbg.show{opacity:1;pointer-events:auto}\n#coachbg button.ok{position:absolute;left:0;right:0;margin:0 auto;width:max-content;bottom:calc(env(safe-area-inset-bottom,0px) + 9vh);min-width:200px;padding:12px 34px;font-size:20px!important;font:17px SlimSerif,Georgia,serif;color:#0d2b26;background:linear-gradient(#6fe0bd,#3bb592);border:2px solid #17324a;border-radius:7px;box-shadow:0 3px 0 #17324a;cursor:pointer}\n#coach{position:relative;width:min(100%,330px);")
rep("function coach(html,step){const c=$('coach');if(!html){c.classList.remove('show');return}if(step&&S.coach[step])return;if(step)S.coach[step]=1;c.innerHTML=html;c.classList.add('show')}\n$('coach').onclick=e=>{if(e.target.classList.contains('skip')){G.skip=1;save()}coach()}",
"""function coach(html,step){const c=$('coach'),bg=$('coachbg');if(!html){c.classList.remove('show');bg.classList.remove('show');return}if(step&&S.coach[step])return;if(step)S.coach[step]=1
 c.innerHTML=html;if(!bg.querySelector('.ok'))bg.insertAdjacentHTML('beforeend','<button class="primary ok">Compris</button>');c.classList.add('show');bg.classList.add('show')}
document.body.appendChild($('coachbg'));$('coachbg').onclick=e=>{if(e.target.classList.contains('skip')){G.skip=1;save()}coach()}""")
# --- camp: smaller Garou, allies away from him, egg timers
rep("g.drawImage(SP.garou_sleep,i*128,0,128,96,-10,my-150,160,120)}\n const spots=[[60,214,1],[128,206,1],[194,206,0],[262,214,0]]",
    "g.drawImage(SP.garou_sleep,i*128,0,128,96,-6,my-118,112,84)}\n const spots=G.garou?[[134,212,1],[204,206,0],[110,190,1],[226,196,0]]:[[60,214,1],[128,206,1],[194,206,0],[262,214,0]]")
rep("px=x+(26+i*17)*s,","px=x+(26+i*28)*s,")
rep(" if(G.incub.some(e=>e.until<=Date.now())){g.font=16*dpr",
""" G.incub.slice(0,2).forEach((e,i)=>{const r=e.until-Date.now();if(r<=0)return;const m=Math.ceil(r/60000),s=m<60?m+' min':Math.floor(m/60)+'h'+String(m%60).padStart(2,'0')
  g.font=12*dpr+'px SlimSerif,serif';const w2=g.measureText(s).width+10*dpr,x2=(fx+(26+i*28)*1.2)*K-w2/2,y2=(fy+(i?24:6))*K
  g.fillStyle='#120a22d8';rr(g,x2,y2,w2,17*dpr,5*dpr);g.fill();g.fillStyle='#ffe7b0';g.textBaseline='middle';g.fillText(s,x2+5*dpr,y2+9*dpr);g.textBaseline='alphabetic'})
 if(G.incub.some(e=>e.until<=Date.now())){g.font=16*dpr""")
open('template.html','w').write(t);print('ok15')
