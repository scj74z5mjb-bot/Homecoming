# Prueba independiente de la v7.87 (spec 6ad, «anotar gastos y ver cuánto te queda pasan a gratis»)

La escribió un agente que no construyó la v7.87 (regla 12), desde el texto de `## 6ad, v7.87` de `docs/HOMECOMING-v7-SPEC.md` y lo que nombra (6u.2 B0 a B9, 6q.3 N6 a N10), sin mirar el diff de los commits de la v7.87. `gratis.py` tiene el docstring con lo que mide, los supuestos y el uso; `_g787.py` el modelo (`modelo87`, `quincena87`), el generador de estados al azar y el lector de pantalla; `mutantes.sh` hace las copias con un error a propósito.

```
CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v787/gratis.py [carpeta-de-la-app]    # SOLO=g04 corre un caso
```

Tiene que fallar con la v7.86 (`/tmp/claude-0/w787-antes/app`) y pasar con la v7.87: con la v7.86 fallan los 10 casos. g11 falla con la regla vieja de la frase (`/tmp/claude-0/w787-ver/app`, 2b880849; también g03, g04 y g05 por el modelo) y pasa con la regla nueva (`/tmp/claude-0/w787-a/app`, 2883cd89).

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
| g11-frase-del-16 | 6ad.2 «La frase de la quincena desde el 16»: «Pasá…» sale de las cajitas (q1 y q2' = q2 − G) y «Esta quincena no alcanza…» no sale; del 1 al 15 igual. 11 casos a mano (la foto, tele ₡100,000, sin G, q1 < 0, el que antes decía «no alcanza», el borde q1 = −q2'), con el PRO apagado, sin grupos y con grupos, la hoja de la quincena, 120 estados al azar con h = 2 y G > 0 y 60 con h = 1 |

## Mutantes (la prueba tiene que poder fallar)

Cada uno es una copia de la v7.87 con un error a propósito (`mutantes.sh <nombre> '<js>'`; el guion se pega antes de `</body>` en la copia). Se corrió con la v7.87 de `proto/v787` (con `V787_N=50 V787_N2=40 V787_N3=40` para los de M1 a M5).

| # | El error | Guion (lo que se pega) | Lo que lo atrapa |
|---|---|---|---|
| M1 | `G` suma 1 de más cuando hay «Otros» | `const _b=bgState;bgState=function(){const r=_b();if(r.O>0&&r.card)r.G+=1;return r}` | g01 (`bgState_a_mano`), g02, g03, g04, g05 |
| M2 | `card` solo mira lo básico, no el salario | `const _b=bgState;bgState=function(){const r=_b();r.card=monthParts().ess>0;return r}` | g01 y g03 (los otros casos siempre traen salario) |
| M3 | `leftNow()` no resta G (Hoy, «Por día» y «Lo que te queda» vuelven a `free`) | `leftNow=function(){return freeCash()}` | g01 (`leftNow`), g02, g03, g04, g05 |
| M4 | la quincena no resta G (`qhp = qh`, como antes de 6ad) | `const _q=proQuin;proQuin=function(){const r=_q();if(r){r.qhp=r.qh;r.q1p=r.q1;r.q2p=r.q2}return r}` | g03, g04, g05 (`C1_*`, `hoja_cuenta_cuadra`, suma); g01 y g02 no tienen quincena |
| M5 | con el PRO apagado `G = 0` (la v7.86) | `const _b=bgState;bgState=function(){const r=_b();if(!r.on&&r.card){r.G=0}return r}` | g01, g02, g03, g04, g05 |
| M6 | lo pegado cae en «Comida» en vez de «Otros» (`proAdd(a,'comida',m,'pegado')`) | copia `/tmp/claude-0/rev787-2/m6-pegar-a-comida/app` | g02 `B3_pegar_va_a_otros` y `B3_pegar_no_mueve_el_numero_grande`; `v780/c06-dos-numeros.py` `Q6_B0_lo_pegado_va_a_otros` |
| M7 | `bgRow` sin `esc()` (nombre del gasto como HTML) | copia `/tmp/claude-0/rev787-2/m5-sin-esc/app` | g02 `X1_*` y `X2_*`, g10 `xss_*` (más «errores de consola») |
| M8 | la hoja de la quincena trae una fila «Otros −₡0» con G = 0 | `const _s=shQuin;shQuin=function(){_s();const bx=[...document.querySelectorAll('.pf-qbox')];const b=bx[new Date().getDate()<=15?0:1];if(!b)return;const rs=b.querySelectorAll('.runway');if(rs.length===3){const r=document.createElement('div');r.className='runway';r.innerHTML='<span>Otros</span><strong>−₡0</strong>';rs[1].after(r)}}` | `v770/t70-r10b.py` `n2_20_hoja` (con el texto de antes pasaba) |
| M9 | la fila de G sale en la caja de la otra quincena | `const _s=shQuin;shQuin=function(){_s();const bx=[...document.querySelectorAll('.pf-qbox')];const h=new Date().getDate()<=15?0:1;const b=bx[h],o=bx[1-h];if(!b||!o)return;const rs=b.querySelectorAll('.runway');if(rs.length===4){o.querySelector('.runway').after(rs[2])}}` | `v770/t70-r10b.py` `*_hoja` de los 5 casos con G > 0 (con el texto de antes pasaba) |
| M10 | desde el 16 vuelve «Esta quincena no alcanza por…» cuando no hay «Pasá» (la regla vieja) | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(r===''&&Q&&Q.h===2&&Q.qh>=0&&Q.qhp<0)return t('pf_q_short',{amount:money(-Q.qhp)});return r}` (sobre 2883cd89) | g11 (`fijo_frase_a_mano`, `fijo_sin_no_alcanza_desde_el_16`, `fijo_hoja_misma_frase`, `azar_nunca_no_alcanza_desde_el_16`) |
| M11 | el borde: «Pasá» no sale cuando q1 = −q2' justo (`>` en vez de `≥`) | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(Q&&Q.h===2&&Q.q2p<0&&Q.q1===-Q.q2p)return '';return r}` | g11 (el caso «tele ₡250,000»: `fijo_frase_a_mano` y `fijo_hoja_misma_frase`) |
| M12 | del 1 al 15 se pierde «Esta quincena no alcanza…» | `const _p=pfQPhrase;pfQPhrase=function(Q){const r=_p(Q);if(Q&&Q.h===1&&Q.qh>=0&&Q.qhp<0)return '';return r}` | g11 (el caso del 1 al 15 con «no alcanza por ₡100,000» y `azar_1a15_sigue_igual`) |
| M13 | el de la revisión xhigh: a `short` se le quita `h===1&&`, o sea «Esta quincena no alcanza» sale también desde el 16 cuando no hay «Pasá» (en la COPIA de 2883cd89: `h===1&&move==null` → `move==null`, 1 sola aparición; M10 hace lo mismo desde afuera) | `sed`-equivalente en Python sobre `/tmp/claude-0/v787s/mut/m13/app/index.html` | g11: la fila «q2 del plan ≥ 0, q2' < 0 por G y q1 < 0 no lo cubre» (es la única de las fijas que lo ve, con la de ₡700,000 de PLAN_C; `fijo_frase_a_mano`, `fijo_hoja_misma_frase`) y el azar |

Las copias de M6 y M7 las hizo la revisión (`/tmp/claude-0/rev787-2/`); no se tocan.

## No comprobado
En iPhone ni en Safari: solo Chromium del contenedor, con la letra que haya (corré también con `FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`).


### g11 · lo que cubre (revisión xhigh de la regla A, 1 nov)
Fijos a mano (cada uno en PRO apagado, PRO sin grupos y PRO con grupos; frase debajo de las cajitas Y en la hoja de la quincena): la foto (tele ₡300,000), tele ₡100,000, tele ₡250,000 (q1 = −q2'),
sin G, el 16 mismo, q1 < 0 sin G / con G chico / con G que ya no deja cubrir, el caso que antes decía «no alcanza» (PLAN_C), el caso 5 de la revisión (q2 ≥ 0 en el plan, q2' < 0, q1 no cubre: sin frase),
del 1 al 15 igual (dos), el borde: día 15 (q1' y q2: «Pasá ₡150,000») contra día 16 con el mismo gasto (q1 y q2': «Pasá ₡100,000»), y día de pago a mitad de mes (pago el 15; el resto de las filas usa pago el 24).
Cambian frente a la regla vieja (2b880849): la foto, tele ₡100,000, tele ₡250,000, el 16 mismo, el caso 5, PLAN_C, el día 16. No cambian: sin G, q1 < 0 sin G, día 15, 1–15.
No cuentan como mutantes (equivalentes, la revisión lo demostró): cambiar el orden de los argumentos de `pl` y usar `pl(q1p, q2p)` con h = 2 (ahí q1p = q1).
