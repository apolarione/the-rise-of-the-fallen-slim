# Patch 23: arena layout. Pod moves toward the centre, Cerbère steps back and
# shrinks, hacked units form a small back row on the far left. Draw order:
# Cerbère, units, Pod -> nothing is ever drawn over Pod.
t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)

rep("slimX=()=>LW/2-40,garouX=()=>slimX()-36","slimX=()=>LW/2-28,garouX=()=>slimX()-58")
# patch19/22 nudged Pod right when Cerbère was up: not needed any more
assert t.count("X+(wolfUp()?7:0)")==2;t=t.replace("X+(wolfUp()?7:0)","X")

# Cerbère companion at ~0.85 scale
rep("const[fi,row]=wolfFrame(now),k=80/244,","const[fi,row]=wolfFrame(now),k=80/244*.85,")

# back row: small units (h <= 24) from x=8 to just behind Pod, drawn over Cerbère's legs but under Pod
# (8..garouX-20 leaves ~17 px: 3 units would stack on one spot)
rep("function allyBox(a,i){const m=a.name==='Braise'?null:byName(a.name),p=picOf(a.name),h=m&&m.sheet?m.fh*m.s:Math.min(34,p.height*2),w=(m&&m.sheet?m.fw:p.width)*h/(m&&m.sheet?m.fh:p.height),n=Math.min(4,S.allies.length),sp=n>1?Math.max(14,(slimX()-28)/(n-1)):0;return[Math.round(Math.max(w*.36,16+i*sp)),GY-h+2,w,h]}",
    "function allyBox(a,i){const m=a.name==='Braise'?null:byName(a.name),p=picOf(a.name),h0=m&&m.sheet?m.fh*m.s:Math.min(34,p.height*2),h=Math.min(24,h0),w=(m&&m.sheet?m.fw:p.width)*h/(m&&m.sheet?m.fh:p.height),n=Math.min(4,S.allies.length),x0=8+w/2,x1=Math.max(x0,slimX()-34-w/2),sp=n>1?(x1-x0)/(n-1):0;return[Math.round(x0+i*sp),GY-h-3,w,h]}")
rep("drawMon(c,a.name,x,y+h+Math.round(Math.sin(now/180+i)*1.5),h,now,true,bl?.3:.95)","drawMon(c,a.name,x,y+h+Math.round(Math.sin(now/180+i)*1.5),h,now,true,bl?.3:.85)")

# HUD: Cerbère / poison line never spills into the monster's bar
rep("</style>","#hp{display:block;max-width:100%;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#hp span{font-size:10px}\n</style>")

# corrosion: compact badge on Pod's name line (keeps the HUD to 3 rows above Pod)
rep("(S.poison?' <span style=\"color:#a6ff7d\">· poison '+S.poison+'</span>':'')","''")
rep("$('life').style.width=100*life/S.max+'%'","$('life').style.width=100*life/S.max+'%'\n if(S.poison)$('sname').insertAdjacentHTML('beforeend',' <span style=\"color:#a6ff7d;font:700 10px ui-monospace,Menlo,monospace\" title=\"Corrosion\">☣'+S.poison+'</span>')")
open('template.html','w').write(t);print('ok23')
