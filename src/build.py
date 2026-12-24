import base64,json
t=open('template.html').read()
rooms={n:'data:image/webp;base64,'+base64.b64encode(open(f'rooms/{n}.webp','rb').read()).decode() for n in ['rdc','cachots','armurerie','sous-sol','pompes','citerne','etage-01','bibliotheque','observatoire']}
out=t.replace('__SLIM__',base64.b64encode(open('slim.webp','rb').read()).decode()).replace('__WOLF__',base64.b64encode(open('wolf/wolf.webp','rb').read()).decode()).replace('__ROOMS__',json.dumps(rooms)).replace('__FONT__',base64.b64encode(open('font/slimserif.ttf','rb').read()).decode())
import glob,os
spr={os.path.basename(f)[:-4]:'data:image/'+f[-3:]+';base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('spr2/*.png')+glob.glob('spr2/*.gif'))}
spr.update({os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('spr2/robot_*.webp'))})
for d,k in (('ui','ui/'),('ui_gau','gau/'),('ui_skin','skin/'),('ui_vei','vei/'),('ui_dal','dal/'),('ui_mod','mod/'),('ui_tir','tir/'),('ui_lis','lis/')):
    spr.update({k+os.path.basename(f)[:-4]:'data:image/png;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(d+'/*.png'))})
spr.update({'dec/'+os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('ui_dec/*.webp'))})
spr.update({'pont/'+os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('ui_pont/*.webp'))})
for n in ('PodTitre','PodTexte'):
    out=out.replace('__'+n.upper()+'__',base64.b64encode(open(f'font/{n}.ttf','rb').read()).decode())
out=out.replace('__SONS__',json.dumps({os.path.basename(f)[:-4]:base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('sons/*.m4a'))}))
out=out.replace('__SPR__',json.dumps(spr))
open('../index.html','w').write(out)
print('ok',len(out))
