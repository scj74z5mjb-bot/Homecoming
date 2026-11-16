# Arma una página de antes y después: python3 pagina.py <config.json>
from PIL import Image, ImageDraw, ImageFont
import base64, io, json, sys
cfg=json.load(open(sys.argv[1]))
FP='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def uri(path,label,bg,sinbanda=False):
    im=Image.open(cfg['capturas']+path).convert('RGB'); w,h=im.size
    if sinbanda:
        b=io.BytesIO(); im.save(b,'WEBP',quality=86,method=6)
        return f'<img src="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}" height="{h}" alt="{label}.">'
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
head+='''
/* Agrandar una imagen con un toque: pasa al doble de ancho dentro de su caja, que se desliza de lado. */
.vz{overflow-x:auto;border-radius:16px;max-width:440px;margin-inline:auto;-webkit-overflow-scrolling:touch}
.vz img{max-width:none;width:100%;border-radius:0;cursor:zoom-in}
.vz.on img{width:200%;cursor:zoom-out}
.toque{font-size:13px;line-height:18px;color:var(--apagado);margin:0}
h3{margin:0;font:700 19px/25px var(--num);letter-spacing:-.01em}
section.sub{margin-top:-10px}
'''
out=head+'</style>\n<main>\n  <header>\n    <h1>'+cfg['h1']+'</h1>\n'+''.join(f'    <p>{p}</p>\n' for p in cfg['intro'])
if cfg.get('tabla'):
    out+='    <div class="tabla"><table>\n      <thead><tr>'+''.join(f'<th>{x}</th>' for x in cfg['tabla'][0])+'</tr></thead>\n      <tbody>\n'
    for r in cfg['tabla'][1:]: out+='        <tr><td>'+r[0]+'</td>'+''.join(f'<td class="n">{x}</td>' for x in r[1:])+'</tr>\n'
    out+='      </tbody></table></div>\n'
out+=''.join(f'    <p class="apagado">{p}</p>\n' for p in cfg.get('notas',[]))+'  </header>\n'
primera=True
for s in cfg['secciones']:
    # "sub": true = parte de la sección de arriba (título más chico). El aviso de agrandar va en la primera sección que trae imágenes.
    tag='h3' if s.get('sub') else 'h2'; cls=' class="sub"' if s.get('sub') else ''
    imgs=''.join('<div class="vz">'+uri(a,l,(37,43,58) if k=='a' else (48,77,181),k=='n')+'</div>' for a,l,k in s.get('imgs',[]))
    out+=f'<section{cls}><{tag}>{s["h"]}</{tag}>'+(f'<p>{s["p"]}</p>' if s.get('p') else '')+(f'<div class="par">{imgs}</div>' if imgs else '')+('<p class="toque">Tocá una imagen para agrandarla. Tocala otra vez para volver.</p>' if primera and imgs else '')+(f'<p class="nota">{s["nota"]}</p>' if s.get('nota') else '')+''.join(f'<p class="nota">· {x}</p>' for x in s.get('lista',[]))+'</section>\n'
    if imgs: primera=False
out+='</main>\n<script>document.addEventListener("click",function(e){var v=e.target.closest&&e.target.closest(".vz");if(!v)return;var r=v.getBoundingClientRect(),g=(v.scrollLeft+e.clientX-r.left)/v.scrollWidth;var on=v.classList.toggle("on");v.scrollLeft=on?Math.max(0,g*v.scrollWidth-r.width/2):0;});</script>\n'
open(cfg['salida'],'w').write(out); print(cfg['salida'],len(out)//1024,'KB')
