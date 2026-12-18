t=open('template.html').read()
def rep(a,b,n=1):
  global t;assert t.count(a)==n,(t.count(a),a[:100]);t=t.replace(a,b)
rep('<span class="num" id="hp"></span></div><button id="quaff" hidden></button>','<span class="num" id="hp"></span></div>')
rep('<div id="status"><button id="tip"','<div id="status"><button id="quaff" hidden></button><button id="tip"')
rep("#quaff{position:absolute;right:8px;top:62px;z-index:9;","#quaff{position:static;flex:none;margin-right:-2px;")
rep("#status{display:flex;","#status #tip{display:none!important}#status #intent{margin-left:auto}@media(max-width:390px){#status{font-size:12px!important;gap:4px!important;padding:0 2px!important}#status #tip{gap:3px}#quaff{padding:1px 6px 1px 2px!important}}@media(max-width:350px){#status #tip .i{display:none}}#status #tip{margin-right:auto}#status{display:flex;")
open('template.html','w').write(t);print('ok17')
