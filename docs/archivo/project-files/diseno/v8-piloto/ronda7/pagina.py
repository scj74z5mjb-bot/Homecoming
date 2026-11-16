# Arma una página de antes y después: python3 pagina.py <config.json>
from PIL import Image, ImageDraw, ImageFont
import base64, io, json, sys
cfg=json.load(open(sys.argv[1]))
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def uri(path,label,bg):
    im=Image.open(cfg['capturas']+path).convert('RGB'); w,h=im.size
    size=52; f=ImageFont.truetype(FP,size); d0=ImageDraw.Draw(im)
    while d0.textlength(label,font=f)>w-40: size-=2; f=ImageFont.truetype(FP,size)
    band=120; c=Image.new('RGB',(w,h+band),tuple(bg)); c.paste(im,(0,band))
    d=ImageDraw.Draw(c); tw=d.textlength(label,font=f); d.text(((w-tw)/2,band/2),label,font=f,fill=(255,255,255),anchor='lm')
    b=io.BytesIO(); c.save(b,'WEBP',quality=84,method=6)
    return f'<img src="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}" height="{h+band}" alt="{label}.">'
t=open(cfg['plantilla']).read()
head=t[:t.find('</style>')]
i=head.find('<title>'); j=head.find('</title>')
head=head[:i]+'<title>'+cfg['title']+head[j:]
out=head+'</style>\n<main>\n  <header>\n    <h1>'+cfg['h1']+'</h1>\n'+''.join(f'    <p>{p}</p>\n' for p in cfg['intro'])
if cfg.get('tabla'):
    out+='    <div class="tabla"><table>\n      <thead><tr>'+''.join(f'<th>{x}</th>' for x in cfg['tabla'][0])+'</tr></thead>\n      <tbody>\n'
    for r in cfg['tabla'][1:]: out+='        <tr><td>'+r[0]+'</td>'+''.join(f'<td class="n">{x}</td>' for x in r[1:])+'</tr>\n'
    out+='      </tbody></table></div>\n'
out+=''.join(f'    <p class="apagado">{p}</p>\n' for p in cfg.get('notas',[]))+'  </header>\n'
for s in cfg['secciones']:
    out+=f'<section><h2>{s["h"]}</h2><p>{s["p"]}</p><div class="par">'+''.join(uri(a,l,(37,43,58) if k=='a' else (48,77,181)) for a,l,k in s['imgs'])+'</div>'+(f'<p class="nota">{s["nota"]}</p>' if s.get('nota') else '')+'</section>\n'
out+='</main>\n'
open(cfg['salida'],'w').write(out); print(cfg['salida'],len(out)//1024,'KB')
