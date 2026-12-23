# The skin chosen in Apparence applies at once, also in the middle of an ascension (BIBLE-SF.md § 0.6 quindecies A).
t=open('template.html').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:120]);t=t.replace(a,b)

rep("// skin worn now: fixed for the whole run, else the chosen one\nconst curSkin=()=>S&&S.p!=null&&S.camp!==2&&S.skin?S.skin:G.skin\n",
"""// skin worn now, and the element it favours (cryo when it has none)
const curSkin=()=>G.skin,aff=()=>skinBy(G.skin).el??1
""")
# the run no longer keeps a skin or an element of its own; older saves may still hold them, unused
rep("  if(G.run&&!G.run.skin)G.run.skin=C[G.run.aff]||G.skin;syncLvl()","  syncLvl()")
rep("S={aff:skinBy(G.skin).el??1,skin:G.skin,p:","S={p:")
rep("S={aff:1,skin:G.skin,p:1,","S={p:1,")
rep("last:S.aff??1}","last:aff()}")
rep("S.aff","aff()",t.count("S.aff"))
rep("txt('Débloqué au niveau '+s.lv,198,182,ink,9,1)","txt('Verrouillé : niveau '+s.lv,198,182,ink,9,1)")
rep("', débloqué au niveau '+SKINS[i].lv","'. Verrouillé : niveau '+SKINS[i].lv")
rep(" if(ok&&S&&S.camp!==2&&s.k!==curSkin())txt('Équipé au prochain départ.',108,334,'#7a3813',9,.5)\n","")
rep("Choisis-le au départ de la prochaine ascension, dans <b>Apparence</b>.","Choisis-le quand tu veux dans <b>Pod</b>, puis <b>Apparence</b> : il s’applique tout de suite.")
for w in['S.skin','S.aff','run.skin','prochain départ','prochaine ascension']:assert w not in t,w
open('template.html','w').write(t)
