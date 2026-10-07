# Página del research del 7 oct: «para-wilmer.md» + las 12 recomendaciones + las 55 decisiones de «SINTESIS.md».
# Uso: python3 build.py <salida.html>. Lee los .md de la carpeta de arriba; las imágenes van embebidas.
import base64, os, re, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)

def uri(ruta):
    with open(ruta, 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

def inline(t):
    t = html.escape(t, quote=False)
    t = t.replace('\\*', '&#42;')
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'~~(.+?)~~', r'<s>\1</s>', t)  # tachado: lo que la verificación dio por falso
    t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)
    return t

def md(texto, base_dir):
    """Markdown mínimo: títulos, párrafos, listas anidadas, imágenes con pie, bloques de código."""
    out, lines, i = [], texto.split('\n'), 0
    stack = []  # (tipo, sangría)
    def cerrar(hasta=-1):
        while stack and stack[-1][1] > hasta:
            out.append('</li></%s>' % stack.pop()[0])
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            cerrar(); j = i + 1; code = []
            while j < len(lines) and not lines[j].startswith('```'):
                code.append(lines[j]); j += 1
            txt = '\n'.join(code)
            out.append('<div class="copiar"><pre id="hosts">%s</pre><button type="button" id="btn-copiar">Copiar la lista</button><span id="copiado" role="status"></span></div>' % html.escape(txt))
            i = j + 1; continue
        m = re.match(r'!\[([^\]]*)\]\(([^)]+)\)\s*$', ln)
        if m:
            cerrar(); cap = ''
            if i + 1 < len(lines) and lines[i + 1].startswith('*'):
                cap = lines[i + 1].strip().strip('*'); i += 1
            ruta = os.path.normpath(os.path.join(base_dir, m.group(2)))
            out.append('<figure><button class="zoom" type="button" aria-label="Ver grande"><img src="%s" alt="%s" loading="lazy"></button><figcaption>%s</figcaption></figure>'
                       % (uri(ruta), html.escape(m.group(1)), inline(cap)))
            i += 1; continue
        h = re.match(r'(#{1,3}) (.*)', ln)
        if h:
            cerrar(); n = len(h.group(1)) + (0 if len(h.group(1)) > 1 else 0)
            out.append('<h%d>%s</h%d>' % (n, inline(h.group(2)), n)); i += 1; continue
        li = re.match(r'( *)(- |(\d+)\. )(.*)', ln)
        if li:
            ind = len(li.group(1)); tipo = 'ol' if li.group(3) else 'ul'
            if stack and stack[-1][1] == ind:
                out.append('</li>')
            elif not stack or stack[-1][1] < ind:
                start = ' start="%s"' % li.group(3) if li.group(3) and li.group(3) != '1' else ''
                out.append('<%s%s>' % (tipo, start)); stack.append((tipo, ind))
            else:
                cerrar(ind)
                if stack and stack[-1][1] == ind: out.append('</li>')
                else: out.append('<%s>' % tipo); stack.append((tipo, ind))
            out.append('<li>' + inline(li.group(4))); i += 1; continue
        if not ln.strip():
            i += 1; continue
        if stack and ln.startswith(' '):  # párrafo dentro de un ítem
            out.append('<p>%s</p>' % inline(ln.strip())); i += 1; continue
        cerrar(); par = [ln.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'(#|!\[|```| *- | *\d+\. )', lines[i]):
            par.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(par)))
    cerrar()
    return '\n'.join(out)

pw = open(os.path.join(BASE, 'para-wilmer.md'), encoding='utf-8').read()
sint = open(os.path.join(BASE, 'SINTESIS.md'), encoding='utf-8').read()
titulo_md, resto = pw.split('\n', 1)
antes, despues = resto.split('\n## Cómo llegué aquí', 1)
m = re.search(r'\n(## (?:Sitios bloqueados|Verificación)[^\n]*)', antes)  # esta sección va después de las decisiones
if m:
    sitios_pw = md(antes[m.start()+1:], BASE); antes = antes[:m.start()]
else:
    sitios_pw = ''
cuerpo_pw = md(antes, BASE)
cierre_pw = md('## Cómo llegué aquí' + despues, BASE)  # va al final de la página

recs = re.findall(r'^### (R\d+)\. (.*)$', sint, re.M)
recs_html = '<ol class="recs">' + ''.join('<li><b>%s.</b> %s</li>' % (r, inline(t)) for r, t in recs) + '</ol>'

sec3 = sint.split('\n## 3. Decisiones para Wilmer', 1)[1].split('\n## 4.', 1)[0]
intro3, *grupos = re.split(r'\n### ', sec3)
dec_html = '<p class="muted">%s</p>' % inline(intro3.strip().split('\n')[0])
for g in grupos:
    nombre, cuerpo = g.split('\n', 1)
    cuenta = len(re.findall(r'^\d+\. ', cuerpo, re.M))
    cuerpo = re.sub(r' \[(?:F\d(?:-\d+)?|M-\d+)(?:, (?:F\d(?:-\d+)?|M-\d+))*\]', '', cuerpo)  # quita las etiquetas de origen [F1-1, M-2]: en la página son ruido
    dec_html += '<details><summary>%s <span class="muted">(%d)</span></summary>%s</details>' % (inline(nombre), cuenta, md(cuerpo, BASE))

CSS = """
/* Lectura en el teléfono: una columna, imágenes que se agrandan al tocar. Paleta del arte de Homecoming. */
:root{--bg:#F6F1E7;--card:#FFFDF8;--fg:#252B3A;--muted:#5A6072;--line:#E3DACB;--accent:#304DB5;--soft:#DBE5F1;--warm:#F8DCC8;
--scrim:rgba(18,22,33,.9);--serif:"Fraunces",Georgia,serif;--sans:"Figtree",system-ui,-apple-system,sans-serif;--mono:ui-monospace,"SF Mono",Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}
body{background:var(--bg);color:var(--fg);font:16px/1.55 var(--sans)}
.wrap{max-width:820px;margin:0 auto;padding-inline:16px;padding-block:24px 64px}
h1{font:600 2rem/1.15 var(--serif);margin:0 0 .3rem;text-wrap:balance}
h2{font:600 1.4rem/1.2 var(--serif);margin:2.2rem 0 .6rem;text-wrap:balance}
h3{font:600 1.1rem/1.3 var(--sans);margin:1.4rem 0 .4rem}
p,li{max-width:68ch}li{margin:.25rem 0}.muted{color:var(--muted)}
a{color:var(--accent)}code{font:.9em var(--mono);background:var(--soft);padding:0 .25em;border-radius:4px;overflow-wrap:anywhere}
.aviso{background:var(--warm);border-radius:14px;padding:12px 16px;margin:14px 0}
figure{margin:18px 0}
.zoom{all:unset;cursor:zoom-in;display:block;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--card)}
.zoom:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
img{display:block;width:100%;height:auto;max-width:100%}
figcaption{font-size:.95rem;color:var(--muted);margin-top:8px}
details{border:1px solid var(--line);border-radius:12px;background:var(--card);padding:4px 14px;margin:10px 0}
summary{cursor:pointer;font-weight:600;padding:8px 0}summary:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.recs li{margin:.35rem 0}
.copiar{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;margin:12px 0}
.copiar pre{font:14px/1.5 var(--mono);margin:0 0 10px;overflow-x:auto;user-select:all}
.copiar button{font:600 15px var(--sans);color:#fff;background:var(--accent);border:0;border-radius:10px;padding:10px 16px;min-height:44px;cursor:pointer}
:root[data-theme="dark"] .copiar button{color:#1B2030}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .copiar button{color:#1B2030}}
.copiar button:focus-visible{outline:3px solid var(--fg);outline-offset:2px}
#copiado{margin-left:10px;color:var(--muted)}
#visor[hidden]{display:none}
#visor{position:fixed;inset:0;background:var(--scrim);display:flex;padding:12px;overflow:auto;z-index:9}
#visor img{margin:auto;max-width:none;width:min(200vw,1600px);height:auto}
"""
JS = """
const v=document.getElementById('visor'),vi=v.querySelector('img');
document.querySelectorAll('.zoom').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');vi.src=i.src;vi.alt=i.alt;v.hidden=false;v.focus();}));
v.addEventListener('click',()=>{v.hidden=true;});document.addEventListener('keydown',e=>{if(e.key==='Escape')v.hidden=true;});
const bc=document.getElementById('btn-copiar');
if(bc){bc.addEventListener('click',()=>{const t=document.getElementById('hosts').textContent,s=document.getElementById('copiado');
const elegir=()=>{const r=document.createRange();r.selectNodeContents(document.getElementById('hosts'));const sel=getSelection();sel.removeAllRanges();sel.addRange(r);s.textContent='Seleccionada: copiala a mano.';};
try{navigator.clipboard.writeText(t).then(()=>{s.textContent='Copiada.';},elegir);}catch(e){elegir();}});}
"""
pagina = f"""<meta charset="utf-8">
<title>Bienvenida y arte tico</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Figtree:wght@400;600&display=swap">
<style>{CSS}</style>
<div class="wrap">
<p class="muted">Homecoming · research del 7 oct 2026</p>
<h1>Bienvenida, arte tico, personaje y app nativa</h1>
<p class="aviso"><b>Ocho frentes, cada uno revisado por un escéptico, y todo el paquete por un revisor independiente. No comprobado en iPhone, en Android, con personas, en ChatGPT ni en el visor de claude.ai.</b> Las fotos de prensa son de cada medio y van solo como referencia. Tocá una imagen para verla grande.</p>
{cuerpo_pw}
<h2>Las 12 recomendaciones, en orden</h2>
<p class="muted">El orden va por riesgo: primero lo que puede dar una cuenta o una promesa falsa, después el arte, las pantallas y lo nativo. El detalle de cada una, con su evidencia y lo que la haría cambiar, está en <code>SINTESIS.md</code> §2.</p>
{recs_html}
<h2>Las 55 decisiones, por tema</h2>
{dec_html}
{sitios_pw}
<p class="muted">Todo está en <code>docs/investigacion/2026-10-07/bienvenida-arte/</code>: empezá por <code>LEEME.md</code>.</p>
{cierre_pw}
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
out = sys.argv[1] if len(sys.argv) > 1 else 'bienvenida-arte.html'
open(out, 'w', encoding='utf-8').write(pagina)
print('bytes', os.path.getsize(out), '· recomendaciones', len(recs), '· grupos', len(grupos))
