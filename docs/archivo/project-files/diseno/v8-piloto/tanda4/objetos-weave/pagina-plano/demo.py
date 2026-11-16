# Arma el bloque «Los objetos, moviéndose» de la página: una prueba de movimiento con los dos juegos planos de Weave y el «Juego suave» (no es la maqueta).
# Uso: python3 -I demo.py  ->  demo.html (se inyecta en la página con armar.sh)
import base64
O='/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/'
N=['puerta','llave','reloj','moneda','chanchito','casita']
ALT={'puerta':'una puerta','llave':'una llave','reloj':'un reloj','moneda':'una moneda','chanchito':'un chanchito','casita':'una casita'}
C={'plano':'plano','capa':'plano-capa','suave':'suave'}
d=lambda j,n:'data:image/webp;base64,'+base64.b64encode(open(f'{O}{C[j]}/{n}.webp','rb').read()).decode()
J='{'+','.join(f"{j}:{{"+','.join(f"{n}:'{d(j,n)}'" for n in N)+'}' for j in ['plano','capa','suave'])+'}'
# tamaño (px), bajada (px), segundos de vaivén, retraso, giro (grados) de cada objeto: cada uno a su ritmo
P={'puerta':(118,0,6.5,0,5),'llave':(94,58,7.5,-2,-7),'reloj':(108,8,5.5,-1,4),'moneda':(88,66,8,-3,-6),'chanchito':(124,18,7,-4,4),'casita':(108,52,6,-2.5,-5)}
una=lambda rep:''.join(f'<img class="fl-o" data-o="{n}" alt="{"" if rep else ALT[n]}"{" aria-hidden=\"true\"" if rep else ""} style="--t:{P[n][0]}px;--y:{P[n][1]}px;--s:{P[n][2]}s;--r:{P[n][3]}s;--g:{P[n][4]}deg">' for n in N)
html=f'''<section><h2>Los objetos, moviéndose</h2><p>Es una prueba de movimiento, no la pantalla final. Los botones cambian el juego de objetos y el fondo. El «Juego suave» está para comparar.</p>
<div class="fl-botones" role="group" aria-label="Qué ver en la prueba">
<button type="button" class="fl-b" data-juego="plano" aria-pressed="true">Juego plano</button><button type="button" class="fl-b" data-juego="capa" aria-pressed="false">Juego plano con una capa</button><button type="button" class="fl-b" data-juego="suave" aria-pressed="false">Juego suave</button>
<button type="button" class="fl-b" data-fondo="noche" aria-pressed="true">De noche</button><button type="button" class="fl-b" data-fondo="dia" aria-pressed="false">De día</button></div>
<div class="fl-tel" data-fondo="noche"><div class="fl-arriba"><p class="fl-marca">homecoming</p><p class="fl-h1">Tu ritmo.<br>Tu plan.</p></div>
<div class="fl-cielo"><div class="fl-banda">{una(0)}{una(1)}</div></div>
<div class="fl-abajo"><span class="fl-btn">Empezar</span><span class="fl-btn fl-2">Ver con datos de ejemplo</span></div></div>
<p class="nota">Los dos botones de la pantalla no hacen nada: son de muestra. Arriba falta el dibujo del logo. Si tu teléfono tiene activado «Reducir movimiento», los objetos se quedan quietos.</p></section>
<script>(function(){{var J={J};var tel=document.querySelector('.fl-tel');function pon(j){{tel.querySelectorAll('.fl-o').forEach(function(i){{i.src=J[j][i.dataset.o];}});}}pon('plano');
document.querySelector('.fl-botones').addEventListener('click',function(e){{var b=e.target.closest('.fl-b');if(!b)return;var k=b.dataset.juego?'juego':'fondo';
document.querySelectorAll('.fl-b[data-'+k+']').forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false');}});if(k==='juego')pon(b.dataset.juego);else tel.dataset.fondo=b.dataset.fondo;}});}})();</script>
'''
css='''
/* Prueba de movimiento: objetos de Weave flotando sobre el fondo de la v8. Colores fijos: es una pantalla del teléfono, no parte de la página. */
.fl-botones{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.fl-b{min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid var(--raya);background:transparent;color:var(--tinta);font:600 15px/20px var(--ui);cursor:pointer}
.fl-b[aria-pressed=true]{background:var(--tinta);color:var(--fondo);border-color:var(--tinta)}
.fl-tel{position:relative;width:100%;max-width:360px;aspect-ratio:440/860;margin-inline:auto;border-radius:36px;overflow:hidden;display:flex;flex-direction:column;color:#F6F1E7;
  background:radial-gradient(130% 55% at 50% 100%,#25408F 0%,rgba(37,64,143,0) 72%),linear-gradient(#0A0E1C 0%,#0D1430 60%,#15224C 100%)}
.fl-tel[data-fondo=dia]{background:radial-gradient(130% 55% at 50% 100%,#F1B38C55 0%,rgba(241,179,140,0) 70%),linear-gradient(#2A44A6 0%,#304DB5 55%,#3B58BF 100%)}
.fl-arriba{padding:22px 24px 0}
.fl-marca{font:700 20px/24px var(--ui);letter-spacing:-.02em;margin:0 0 28px}
.fl-h1{font:400 34px/40px var(--ui);letter-spacing:-.02em;margin:0;max-width:none}
.fl-cielo{flex:1;min-height:0;display:flex;align-items:center;overflow:hidden}
.fl-banda{display:flex;align-items:flex-start;width:max-content;animation:fl-corre 44s linear infinite}
.fl-o{display:block;flex:none;width:var(--t);max-width:none;height:auto;margin:var(--y) 22px 0;border-radius:0;animation:fl-flota var(--s) ease-in-out var(--r) infinite alternate}
@keyframes fl-corre{to{transform:translateX(-50%)}}
@keyframes fl-flota{from{transform:translateY(-9px) rotate(calc(var(--g)*-1))}to{transform:translateY(9px) rotate(var(--g))}}
.fl-abajo{display:flex;flex-direction:column;gap:8px;padding:0 24px 28px}
.fl-btn{display:grid;place-items:center;min-height:56px;border-radius:999px;background:#F1B38C;color:#252B3A;font:700 17px/24px var(--ui)}
.fl-btn.fl-2{background:rgba(246,241,231,.14);color:#F6F1E7;font-weight:600}
@media (prefers-reduced-motion:reduce){.fl-banda,.fl-o{animation:none}}
'''
open('demo.html','w').write(html); open('demo.css','w').write(css); print(len(html))
