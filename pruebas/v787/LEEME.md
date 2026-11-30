# Prueba independiente de la v7.87 (spec 6ad, «anotar gastos y ver cuánto te queda pasan a gratis»)

La escribió un agente que no construyó la v7.87 (regla 12), desde el texto de `## 6ad, v7.87` de `docs/HOMECOMING-v7-SPEC.md` y lo que nombra (6u.2 B0 a B9, 6q.3 N6 a N10), sin mirar el diff de los commits de la v7.87. `gratis.py` tiene el docstring con lo que mide, los supuestos y el uso; `_g787.py` el modelo (`modelo87`, `quincena87`), el generador de estados al azar y el lector de pantalla; `mutantes.sh` hace las copias con un error a propósito.

```
CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v787/gratis.py [carpeta-de-la-app]    # SOLO=g04 corre un caso
```

Tiene que fallar con la v7.86 (`/tmp/claude-0/w787-antes/app`) y pasar con la v7.87: con la v7.86 fallan los 10 casos. g11 pasa con la regla E (nota E de 6ad.2, `proto/v787` desde `ce596867`) y falla con las dos reglas anteriores: la A de la frase (`/tmp/claude-0/w787-a/app`, 2883cd89) y la B (`/tmp/claude-0/w787-ver/app`, 2b880849). g03, g04 y g05 también cambian con la regla E (el modelo reparte G por fecha).

## Casos

| Caso | Qué mide |
|---|---|
| g01-bgstate | `bgState()` (on, ok, card, M, Sg, O, X, G) en los 4 casos PRO × grupos y con salario 0 o lo básico 0; `leftNow()` = `freeCash()` − G |
| g02-apagado | los números del caso de 6ad.2 escritos a mano; anotar a mano, pegar (un comercio nuevo va a «Otros» y no mueve el número grande), «Lo que anotaste ›», cada gasto, cambiar el grupo, quitar; nombres con HTML (regla 6) en la lista y en la hoja del gasto |
| g03-azar | 220 estados al azar contra el modelo |
| g04-invariante | 140 pares PRO prendido (grupos válidos) y apagado: lo mismo en «Lo que te queda», «Por día», Hoy, «Tu mes» y la quincena, antes de «Guardar» |
| g05-quincena | las dos cajitas suman «Lo que te queda» (±₡0,50): 5 casos de C1 con números a mano, la hoja de la quincena y 150 al azar |
| g06-sin-grupos | PRO prendido sin grupos; «Guardar» con montos que suman lo básico (no mueve nada) y con otros (B8) |
| g07-puertas | la puerta de «Lo básico» con y sin el PRO |
| g08-casos-6ad7 | los casos de 6ad.7, la hoja del salario sin `S.pro`, los consejos |
| g09-textos | los textos de 6ad.5 en ES y EN |
| g10-galeria | 440 × 956 de día y de noche, capturas en `V787_GALERIA` (por defecto `/tmp/claude-0/v787s/galeria`) y sin desbordes; nombres con HTML en la lista y la hoja del gasto |
| g11-frase-del-16 | 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z): desde el 16, G se reparte por la fecha de cada gasto (G1 de L al 15, G2 el resto); q1' = q1 − G1, q2' = q2 − G2; «Pasá…» con q1' y q2' todos los días; «Esta quincena no alcanza…» no sale del 16 al fin de mes; la hoja trae en cada caja su fila de G (nombre de B7 con su parte) solo si es > 0 y «Queda» con q1' o q2'; del 1 al 15 igual. 31 casos a mano (los ejemplos del spec, gasto solo antes / solo después / en las dos, los tres nombres, día de pago a mitad de mes, pago el 15 y el 16 con la ventana vacía, el borde 15/16), con el PRO apagado, sin grupos y con grupos, debajo de las cajitas y en la hoja; 120 estados al azar con h = 2 y G > 0 (la hoja en la mitad) y 60 con h = 1 |

## Mutantes (la prueba tiene que poder fallar)

Cada uno es una copia de la v7.87 con un error a propósito (`mutantes.sh <nombre> '<js>'`; el guion se pega antes de `</body>` en la copia). Se corrió con la v7.87 de `proto/v787` (con `V787_N=50 V787_N2=40 V787_N3=40` para los de M1 a M5).

| # | El error | Guion (lo que se pega) | Lo que lo atrapa |
|---|---|---|---|
| M1 | `G` suma 1 de más cuando hay «Otros» | `const _b=bgState;bgState=function(){const r=_b.apply(this,arguments);if(r.O>0&&r.card)r.G+=1;return r}` | g01 (`bgState_a_mano`), g02, g03, g04, g05 |
| M2 | `card` solo mira lo básico, no el salario | `const _b=bgState;bgState=function(){const r=_b.apply(this,arguments);r.card=monthParts().ess>0;return r}` | g01 y g03 (los otros casos siempre traen salario) |
| M3 | `leftNow()` no resta G (Hoy, «Por día» y «Lo que te queda» vuelven a `free`) | `leftNow=function(){return freeCash()}` | g01 (`leftNow`), g02, g03, g04, g05 |
| M4 | la quincena no resta G (`qhp = qh`, como antes de 6ad) | `const _q=proQuin;proQuin=function(){const r=_q();if(r){r.qhp=r.qh;r.q1p=r.q1;r.q2p=r.q2}return r}` | g03, g04, g05 (`C1_*`, `hoja_cuenta_cuadra`, suma); g01 y g02 no tienen quincena |
| M5 | con el PRO apagado `G = 0` (la v7.86) | `const _b=bgState;bgState=function(){const r=_b.apply(this,arguments);if(!r.on&&r.card){r.G=0}return r}` | g01, g02, g03, g04, g05 |
| M6 | lo pegado cae en «Comida» en vez de «Otros» (`proAdd(a,'comida',m,'pegado')`) | copia `/tmp/claude-0/rev787-2/m6-pegar-a-comida/app` | g02 `B3_pegar_va_a_otros` y `B3_pegar_no_mueve_el_numero_grande`; `v780/c06-dos-numeros.py` `Q6_B0_lo_pegado_va_a_otros` |
| M7 | `bgRow` sin `esc()` (nombre del gasto como HTML) | copia `/tmp/claude-0/rev787-2/m5-sin-esc/app` | g02 `X1_*` y `X2_*`, g10 `xss_*` (más «errores de consola») |
| M8 | la hoja de la quincena trae una fila «Otros −₡0» con G = 0 | `const _s=shQuin;shQuin=function(){_s();const bx=[...document.querySelectorAll('.pf-qbox')];const b=bx[new Date().getDate()<=15?0:1];if(!b)return;const rs=b.querySelectorAll('.runway');if(rs.length===3){const r=document.createElement('div');r.className='runway';r.innerHTML='<span>Otros</span><strong>−₡0</strong>';rs[1].after(r)}}` | `v770/t70-r10b.py` `n2_20_hoja` (con el texto de antes pasaba) |
| M9 | la fila de G sale en la caja de la otra quincena | `const _s=shQuin;shQuin=function(){_s();const bx=[...document.querySelectorAll('.pf-qbox')];const h=new Date().getDate()<=15?0:1;const b=bx[h],o=bx[1-h];if(!b||!o)return;const rs=b.querySelectorAll('.runway');if(rs.length===4){o.querySelector('.runway').after(rs[2])}}` | `v770/t70-r10b.py` `*_hoja` de los 5 casos con G > 0 (con el texto de antes pasaba) |
| M10 | (regla A, 2883cd89; con la E ver E17) desde el 16 vuelve «Esta quincena no alcanza por…» cuando no hay «Pasá» (la regla vieja) | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(r===''&&Q&&Q.h===2&&Q.qh>=0&&Q.qhp<0)return t('pf_q_short',{amount:money(-Q.qhp)});return r}` (sobre 2883cd89) | g11 (`fijo_frase_a_mano`, `fijo_sin_no_alcanza_desde_el_16`, `fijo_hoja_misma_frase`, `azar_nunca_no_alcanza_desde_el_16`) |
| M11 | (regla A; con la E ver E18) el borde: «Pasá» no sale cuando q1 = −q2' justo (`>` en vez de `≥`) | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(Q&&Q.h===2&&Q.q2p<0&&Q.q1===-Q.q2p)return '';return r}` | g11 (el caso «tele ₡250,000»: `fijo_frase_a_mano` y `fijo_hoja_misma_frase`) |
| M12 | (regla A y E; ver E19) del 1 al 15 se pierde «Esta quincena no alcanza…» | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(Q&&Q.h===1&&Q.qh>=0&&Q.qhp<0)return '';return r}` | g11 (el caso del 1 al 15 con «no alcanza por ₡100,000» y `azar_1a15_sigue_igual`) |
| M13 | (regla A; con la E ver E21) el de la revisión xhigh: a `short` se le quita `h===1&&`, o sea «Esta quincena no alcanza» sale también desde el 16 cuando no hay «Pasá» (en la COPIA de 2883cd89: `h===1&&move==null` → `move==null`, 1 sola aparición; M10 hace lo mismo desde afuera) | `sed`-equivalente en Python sobre `/tmp/claude-0/v787s/mut/m13/app/index.html` | g11: la fila «q2 del plan ≥ 0, q2' < 0 por G y q1 < 0 no lo cubre» (es la única de las fijas que lo ve, con la de ₡700,000 de PLAN_C; `fijo_frase_a_mano`, `fijo_hoja_misma_frase`) y el azar |
| E14 | nota E: G1 = G desde el 16 (toda la G a la primera, la segunda queda con q2): la suma cuadra pero el reparto no | `const _pq=proQuin;proQuin=function(){const r=_pq.apply(this,arguments);if(!r\|\|r.h!==2)return r;let a=r.G1,b=r.G2;a=a+b;b=0;r.G1=a;r.G2=b;r.q1p=r.q1-a;r.q2p=r.q2-b;r.qhp=r.q2p;const pl=function(u,v){return (u<0&&v>=-u)?-u:((v<0&&u>=-v)?-v:null)};r.move=pl(r.q1p,r.q2p);r.short=null;return r};` (sobre ce596867) | g11: `fijo_primera_a_mano`, `fijo_segunda_a_mano`, `fijo_frase_a_mano`, `fijo_hoja_fila_G_caja_*`, `azar_la_frase_sale_de_q1p_y_q2p` |
| E15 | nota E: intercambio, la primera resta G2 y la segunda G1 | igual que E14 con `const t=a;a=b;b=t;` en vez de `a=a+b;b=0;` | g11 (mismos) |
| E16 | nota E: la primera resta G (G1 + G2) y la segunda G2 (G2 se resta dos veces; ya no suman lo que te queda) | igual con `a=a+b;` | g11: `fijo_primera_a_mano`, `g11_suma`, `fijo_hoja_queda_caja_1`, el azar |
| E17 | desde el 16 vuelve «Esta quincena no alcanza por…» cuando no hay «Pasá» y q2 ≥ 0 con q2' < 0 | `const _pf=pfQPhrase;pfQPhrase=function(Q){const r=_pf(Q);if(r===''&&Q&&Q.h===2&&Q.q2>=0&&Q.q2p<0)return t('pf_q_short',{amount:money(-Q.q2p)});return r};` | g11: `fijo_frase_a_mano`, `fijo_sin_no_alcanza_desde_el_16`, `fijo_hoja_misma_frase`, `azar_nunca_no_alcanza_desde_el_16` |
| E18 | el borde de N9: «Pasá» no sale cuando q1' = −q2' justo | `const _pf=pfQPhrase;pfQPhrase=function(Q){const r=_pf(Q);if(Q&&Q.q2p<0&&Q.q1p===-Q.q2p)return '';return r};` | g11: el caso «tele ₡250,000» (`fijo_frase_a_mano`, `fijo_hoja_misma_frase`) |
| E19 | del 1 al 15 se pierde «Esta quincena no alcanza…» | `const _pf=pfQPhrase;pfQPhrase=function(Q){const r=_pf(Q);if(Q&&Q.h===1&&r===t('pf_q_short',{amount:money(-Q.q1p)}))return '';return r};` | g11: el caso «del 1 al 15: no alcanza por ₡100,000» y `azar_1a15_sigue_igual` |
| E21 | el de la revisión xhigh sobre el código de la regla E: a `short` se le quita `h===1&&` (en la COPIA de ce596867: `h===1&&move==null` → `move==null`, 1 aparición) | copia `/tmp/claude-0/v787s/mut/e21-short-sin-h1/app` | g11: `fijo_frase_a_mano` (el caso «q2 del plan ≥ 0, q2' < 0 por lo de después del 16 y q1 < 0 no lo cubre»), `fijo_sin_no_alcanza_desde_el_16`, `azar_nunca_no_alcanza_desde_el_16` |
| E22 | revisión de la nota E (a): G1 cuenta hasta el 16 en vez del 15 (ventana `L ≤ d ≤ día 16`) | `proQuin` envuelto que recalcula G1 desde `S.pro.g` con `L = localISO(paydays().last)` y tope `mes+'16'` (G2 = G − G1; q1', q2', `move`, `short` rehechos) | g11: «pago el 16, hoy el 16» (un gasto del 16 se va a la primera) y «pago el 15, hoy el 16» |
| E23 | (b) G1 sin los gastos del mes pasado (desde el día 1 del mes) | igual con desde `L > mes+'01' ? L : mes+'01'` y tope `mes+'15'` | g11: «revisión (b): pago el 24, hoy el 20, ₡350,000 el 26 sep» (`fijo_primera_a_mano`, `fijo_hoja_fila_G_caja_1`) |
| E24 | (c) la segunda caja de la hoja nombra la fila con todo `O` en vez de `O − O1` | `shQuin` envuelto que reescribe el nombre de la fila de G de `#pfQB2` con `bgState().O` | g11: «revisión (c): ₡50,000 de Otros y ₡700,000 de Comida el 10, ₡200,000 de Comida el 20» (`fijo_hoja_fila_G_caja_2`) y el azar de la hoja |

Las copias de M6 y M7 las hizo la revisión (`/tmp/claude-0/rev787-2/`); no se tocan.

**K221 (30 nov), de la revisión de K198 (`revision/2026-11-30-k198/INFORME.md` y `MUTANTES.md`, detalles 4 y 5):**
- Los guiones de M1, M2 y M5 llamaban `_b()` sin argumento. `bgState(fin)` recibe la fecha de corte y, desde la nota E, `proQuin()` llama `bgState(hoy.slice(0,7)+'-15')` para G1; sin el argumento, desde el 16 el reparto de la quincena salía mal aunque el error del mutante no lo tocara (el envoltorio solo, sin error, fallaba 4 casos). Ahora llaman `_b.apply(this,arguments)`.
- Con «Sin PRO» (K134, capa 69) el PRO está prendido siempre: M5 («con el PRO apagado `G = 0`») ya no cambia lo que se ve ni lo que mide `gratis.py` (M5 sin el defecto del envoltorio: 0 de 6 casos fallan). Solo actúa en el render de antes de que la capa 69 prenda el PRO. Queda como mutante equivalente en lo que se ve; la columna «Lo que lo atrapa» de M5 es de la v7.87.
- Fila que faltaba, de 2811a45b: **C69**, la capa 69 apagada (`window.__v8ProBeta=false;` al principio de `<head>`). La atrapan los 6 casos de la versión corta (`SOLO=g01,g02,g03,g04,g05,g11`).
- Con `SIN_PRO`, g04 compara grupos válidos contra grupos que suman lo básico + 1 (pares pares) o sin grupos (pares impares), no contra el mismo estado guardado apagado, que la capa 69 deja igual en pantalla (detalle 2). Así R1b (sin grupos válidos, G = Sg − M + O sin máx(0, …)) falla por cifras en g04 y no solo por errores de consola.

## No comprobado
En iPhone ni en Safari: solo Chromium del contenedor, con la letra que haya (corré también con `FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`).


### g11 · lo que cubre (nota E de 6ad.2, 1 nov)
Fijos a mano, con los números escritos desde el spec (cada uno en PRO apagado, PRO sin grupos y PRO con grupos; la frase debajo de las cajitas Y en la hoja, y en la hoja las dos cajas con su fila de G a mano):
los dos ejemplos del spec (nota E: 16 oct, pago el 30, ₡372,000 → «Pasá ₡122,000»; la foto con ₡100,000 el 10 → «Pasá ₡350,000» y con ₡200,000 más el 20 → sin frase), solo después del 16 (la foto de antes, tele ₡100,000,
tele ₡250,000 con q1' = −q2'), sin G, solo antes del 16, q1 < 0 (sin G y con G), el caso 5 de la revisión (q2 ≥ 0 en el plan, q2' < 0, nada cubre: sin frase), el que antes decía «no alcanza» (PLAN_C),
gastos en las dos quincenas con los tres nombres, pasarse de lo básico antes y después del 16, día de pago a mitad de mes (pago el 24 con gasto del 26 sep; pago el 10), pago el 15 con hoy 16, pago el 16 con hoy 16 y pago el 20
(ventana de G1 vacía), el borde 15/16 (el mismo gasto el 15 y el 16; un gasto del 15 contra uno del 16 el mismo día), y dos del 1 al 15 como siempre (con «Esta quincena no alcanza»).
q1' + q2' = lo que te queda se comprueba en cada uno (a mano y con el modelo) y en los 120 del azar.
Cambian frente a la regla A (2883cd89): todos los que tienen G1 > 0 con h = 2. Cambian frente a la B (2b880849): además todos los de «Pasá» con G2 > 0 y los que dicen «no alcanza».
No cuentan como mutantes (equivalentes): cambiar el orden de los argumentos de `pl` y usar `pl(q1p, q2p)` con h = 2 y G1 = 0.
Y los de la revisión de la nota E (informe `revision/v787-nota-e-revision-2026-11-01.md` §2 y §4): (a) pago el 16, hoy 16 con un gasto del 16 y pago el 15, hoy 20 (G1 ₡200,000, G2 ₡300,000, Primera ₡50,000, Segunda −₡50,000, «Pasá ₡50,000»); (b) pago el 24, hoy 20 oct, ₡350,000 el 26 sep (Primera −₡100,000, Segunda ₡250,000, «Pasá ₡100,000», fila «Otros −₡350,000» en la primera caja); (c) ₡50,000 de Otros y ₡700,000 de Comida el 10, ₡200,000 de Comida el 20 (la segunda caja «Lo que te pasaste −₡100,000», no «Otros y lo que te pasaste»); y los dos de §2.4.
Nota N6: `proQuin()` sigue devolviendo `qhp = qh − G` (G entero), que desde el 16 ya no es ninguna cajita. Ni los modelos ni las pruebas lo leen como «la de hoy»: usan `q1p` y `q2p` (o el texto de `#pfQ1`, `#pfQ2`).

## medianoche.py (1 nov, hallazgo del revisor independiente 15:12Z)
La quincena cambia a medianoche de Costa Rica, no de UTC: 8 relojes (15/16 y 31 oct/1 nov, en hora CR y en UTC). La escribió App (no otro agente); la revisó el revisor independiente a las 15:18Z y sus arreglos (cambio de mes, frase leída en #pfQPh, Segunda exacta) están aplicados sin segunda revisión. Falla con el mutante que toma la fecha UTC en proQuin (5 de 8 relojes).
