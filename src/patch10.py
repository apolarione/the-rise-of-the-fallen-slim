import json
t=open('template.html').read()
for a,b in json.load(open('live_edits.json')):
  assert t.count(a)==1,a[:80];t=t.replace(a,b)
open('template.html','w').write(t);print('ok10')
