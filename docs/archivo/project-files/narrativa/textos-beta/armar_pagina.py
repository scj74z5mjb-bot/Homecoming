"""Arma pagina.html desde textos.json (una sola fuente para los textos).
Uso: python3 armar_pagina.py <imagen_post.jpg> <salida.html>"""
import json, sys, base64, html, re, os

AQUI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(AQUI, 'textos.json'), encoding='utf-8'))
img = base64.b64encode(open(sys.argv[1], 'rb').read()).decode()
salida = sys.argv[2]


def burbuja(t):
    t = html.escape(t)
    t = re.sub(r'\[([^\]]+)\]', r'<span class="hueco">[\1]</span>', t)
    return t.replace('\n', '<br>')


def tarjeta(o, extra=''):
    rec = '<span class="chip">Recomendada</span>' if o['recomendada'] else ''
    return f'''
    <article class="op{' rec' if o['recomendada'] else ''}" id="{o['id'].lower()}">
      <header class="op-cab"><span class="letra">{o['id']}</span><h3>{html.escape(o['nombre'])}</h3>{rec}</header>
      {extra}
      <div class="msg" id="t-{o['id']}">{burbuja(o['texto'])}</div>
      <textarea class="crudo" id="c-{o['id']}" readonly aria-hidden="true" tabindex="-1">{html.escape(o['texto'])}</textarea>
      <div class="pie"><p class="porque">{html.escape(o['porque'])}</p>
      <button type="button" class="copiar" data-id="{o['id']}">Copiar</button></div>
    </article>'''


secciones = []
for g in d['grupos']:
    cards = []
    for o in g['opciones']:
        cards.append(tarjeta(o))
    foto = ''
    if g['id'] == 'rd':
        foto = f'<figure class="foto"><img class="post-img" src="data:image/jpeg;base64,{img}" alt="Ilustración de los reels: una mujer toma café en el corredor de su casa, con verja y casas del barrio atrás."><figcaption>Foto para las dos: el corredor del reel E2, que ya cerraste.</figcaption></figure>'
    secciones.append(f'''
  <section class="grupo" id="{g['id']}">
    <h2>{html.escape(g['titulo'])}</h2>
    <p class="para">{re.sub(r'([A-Z]{2})-(\d)', r'<span class="nw">\1-\2</span>', html.escape(g['para']))}</p>{foto}
    <div class="ops">{''.join(cards)}</div>
  </section>''')

pagina = f'''<title>Invitación a la beta</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap">
<style>
/* Una columna de lectura para el teléfono: secciones por canal, cada borrador como un mensaje listo para copiar. */
:root {{
  --papel: #F6F1E7; --tinta: #252B3A; --indigo: #304DB5; --celeste: #DBE5F1;
  --albaricoque: #F2A97E; --durazno: #F8DCC8; --tenue: #5A6072; --linea: #DDD5C6;
  --burbuja: #FFFDF8; --hueco-bg: #F8DCC8; --hueco-fg: #7A3D16;
  --letra: "Plus Jakarta Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --papel: #1C2130; --tinta: #ECE7DC; --indigo: #9DB5F5; --celeste: #2D3A5C;
  --albaricoque: #F2A97E; --durazno: #4A3426; --tenue: #A9AEBD; --linea: #3A4254;
  --burbuja: #252C3C; --hueco-bg: #4A3426; --hueco-fg: #F8DCC8; color-scheme: dark }} }}
:root[data-theme="dark"] {{
  --papel: #1C2130; --tinta: #ECE7DC; --indigo: #9DB5F5; --celeste: #2D3A5C;
  --albaricoque: #F2A97E; --durazno: #4A3426; --tenue: #A9AEBD; --linea: #3A4254;
  --burbuja: #252C3C; --hueco-bg: #4A3426; --hueco-fg: #F8DCC8; color-scheme: dark }}
* {{ box-sizing: border-box }}
body {{ background: var(--papel); color: var(--tinta); font: 17px/1.5 var(--letra);
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
main {{ max-width: 560px; margin: 0 auto; padding-block: 28px 64px; display: flex; flex-direction: column; gap: 36px }}
h1 {{ font-size: 1.9rem; line-height: 1.12; font-weight: 800; letter-spacing: -.02em; margin: 0 0 10px; text-wrap: balance }}
h2 {{ font-size: 1.3rem; font-weight: 800; margin: 0; text-wrap: balance }}
h3 {{ font-size: 1.02rem; font-weight: 700; margin: 0; min-width: 0 }}
p {{ margin: 0 }}
.intro p {{ color: var(--tenue) }}
.estado {{ display: inline-block; margin-top: 12px; padding: 6px 12px; border-radius: 999px; background: var(--celeste); color: var(--indigo); font-weight: 700; font-size: .9rem }}
.grupo {{ display: flex; flex-direction: column; gap: 8px }}
.para {{ color: var(--tenue); font-size: .95rem }}
.ops {{ display: flex; flex-direction: column; gap: 16px; margin-top: 8px }}
.op {{ border: 1px solid var(--linea); border-radius: 20px; padding: 16px; display: flex; flex-direction: column; gap: 12px; min-width: 0 }}
.op.rec {{ border: 2px solid var(--indigo) }}
.op-cab {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap }}
.letra {{ font-weight: 800; font-size: 1.15rem; color: var(--papel); background: var(--tinta); border-radius: 10px; padding: 2px 10px; font-variant-numeric: tabular-nums }}
.chip {{ font-size: .8rem; font-weight: 700; color: var(--indigo); background: var(--celeste); border-radius: 999px; padding: 3px 10px }}
.msg {{ background: var(--burbuja); border-radius: 4px 18px 18px 18px; padding: 14px 16px; font-size: 1rem; line-height: 1.55; overflow-wrap: anywhere; border: 1px solid var(--linea) }}
.hueco {{ background: var(--hueco-bg); color: var(--hueco-fg); border-radius: 6px; padding: 0 4px; font-weight: 600 }}
.post-img {{ width: 100%; max-width: 100%; aspect-ratio: 4 / 5; object-fit: cover; border-radius: 14px; display: block }}
.foto {{ margin: 8px 0 0; display: flex; flex-direction: column; gap: 6px }}
figcaption {{ color: var(--tenue); font-size: .88rem }}
.nw {{ white-space: nowrap }}
.pie {{ display: flex; gap: 12px; align-items: flex-start; justify-content: space-between }}
.porque {{ color: var(--tenue); font-size: .92rem; min-width: 0 }}
.copiar {{ flex: none; font: 700 .95rem var(--letra); color: #fff; background: var(--indigo); border: 0; border-radius: 12px; padding: 10px 16px; min-height: 44px; cursor: pointer }}
:root[data-theme="dark"] .copiar {{ color: #1C2130 }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) .copiar {{ color: #1C2130 }} }}
.copiar:focus-visible {{ outline: 3px solid var(--albaricoque); outline-offset: 2px }}
.crudo {{ position: absolute; left: -9999px; width: 1px; height: 1px; opacity: 0 }}
.notas {{ display: flex; flex-direction: column; gap: 12px }}
.notas ul + h2 {{ margin-top: 12px }}
.notas ul {{ margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px }}
.notas li {{ font-size: .97rem }}
.decision {{ background: var(--durazno); border-radius: 18px; padding: 16px; font-weight: 600 }}
</style>
<main>
  <div class="intro">
    <h1>Textos para invitar a la beta</h1>
    <p>Dos opciones por canal. La recomendada va con borde azul. Lo que está entre corchetes lo llenás vos.</p>
    <span class="estado">Borradores. No se mandó nada.</span>
  </div>
  {''.join(secciones)}
  <section class="notas" id="notas">
    <h2>Tus frases: lo que cambié y lo que choca</h2>
    <ul>
      <li>«Sin conectar tu banco, sin cuenta, en colones.» Va tal cual en WA-1, WA-2, RD-1 y RD-2. Ojo: el 3 nov marcamos «sin cuenta, sin banco» como lista de negaciones que suena a anuncio o a IA. La usé porque la pediste. Si querés, la cambio por «No necesitás cuenta.», que es lo que dice la app.</li>
      <li>«Se puede ahorrar, pagar menos intereses y vivir mejor.» Puse «menos»: en lo que me llegó, esa palabra venía entre corchetes. Va en RD-1.</li>
      <li>La frase del PRO va solo en GR-1. Quité «ahora», porque en la beta no se cobra nada. Si con «ahora» querías decir «ahora que ya sabés», se puede dejar.</li>
      <li>En esa misma frase, «pierdas» y «puedas» van en tuteo. En voseo serían «perdás» y «podás». Las dejé como las dijiste.</li>
      <li>«Te podemos acompañar y corregir» se puede leer como una persona que te acompaña. El coach humano está descartado. Por eso no recomiendo GR-1.</li>
    </ul>
    <h2>Lo que agregué</h2>
    <ul>
      <li>«Nunca te voy a pedir claves, códigos ni un SINPE.» Viene del plan de pruebas de setiembre. Un mensaje de deudas con un enlace se puede confundir con una estafa.</li>
      <li>«Capturas, solo a mí por privado. En el grupo todos ven todo.» Una captura sin montos igual muestra horas y nombres de deudas.</li>
      <li>WA-1 avisa que es un grupo. En un grupo de WhatsApp cada persona ve el número de las demás, y se sabe que tienen deudas.</li>
    </ul>
    <h2>Lo que no está comprobado</h2>
    <ul>
      <li>No probé cómo se ven en WhatsApp, Facebook ni Instagram de verdad, ni esta página en tu iPhone.</li>
      <li>No sé cuántas personas querés en la beta. El spec habla de 5 a 8, con al menos una en Android. Por eso los textos dicen «unas pocas».</li>
      <li>La foto es el corredor del reel E2 v12.3, que cerraste el 5 nov. No es arte nuevo. Se ve un patio con verja, no casas pegadas.</li>
    </ul>
  </section>
  <p class="decision">Te recomiendo WA-1, RD-1 y GR-2. Cambiá lo que no te suene a vos: estos textos se mandan con tu nombre.</p>
</main>
<script>
document.querySelectorAll('.copiar').forEach(function (b) {{
  b.addEventListener('click', function () {{
    var id = b.getAttribute('data-id');
    var ta = document.getElementById('c-' + id);
    var listo = function () {{ b.textContent = 'Copiado'; setTimeout(function () {{ b.textContent = 'Copiar'; }}, 1600); }};
    var aMano = function () {{
      try {{ ta.style.left = '0'; ta.select(); ta.setSelectionRange(0, ta.value.length);
        var ok = document.execCommand && document.execCommand('copy'); ta.style.left = '-9999px';
        if (ok) listo(); else b.textContent = 'Seleccioná y copiá a mano'; }}
      catch (e) {{ b.textContent = 'Seleccioná y copiá a mano'; }}
    }};
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(ta.value).then(listo, aMano);
    }} else {{ aMano(); }}
  }});
}});
</script>
'''
open(salida, 'w', encoding='utf-8').write(pagina)
print('escrita', salida, len(pagina), 'bytes')
