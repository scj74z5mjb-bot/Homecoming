# Prueba independiente de la v7.88 (spec 6ag, «La hoja del PRO dice qué trae, con un ejemplo»)

La escribió un agente que no construyó la v7.88 (regla 12), desde el texto de `## 6ag`, `6ag.1` y `6ag.2` de `docs/HOMECOMING-v7-SPEC.md` y lo que nombran (6u D4 y D5, 6q.4 3, 6m.2), sin leer `shPro` ni `proEx`. La hoja se abre tocando la fila del PRO en Tu plata (y una vez con `shPro()` para comparar) y se lee solo el DOM. `pro_ej.py` tiene en el docstring lo que mide, los supuestos y el uso. Usa el arnés de `v780/_v780.py` y `v787/_g787.py`.

```
CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v788/pro_ej.py [carpeta-de-la-app]    # SOLO=e02 corre un caso
```

Tiene que fallar con la v7.87 (`proto/v787`, ce596867) y pasar con la v7.88. Con la v7.87 fallan los 5 casos, y con la v7.88 pasan los 5 (3,980 comprobaciones), también con la letra angosta (e01 y e04).

## Casos

| Caso | Qué mide |
|---|---|
| e01-orden | PRO apagado y prendido × ES y EN × día y noche × 320, 390 y 440 (24 hojas): el orden (`pp_off_1`, «Un ejemplo», Casa, Gustitos, `pp_ex_n`, el precio) en el DOM y en el lector de pantalla; nombre, monto, «de …» o «te pasaste» y barrita en cada cajita; lado a lado y del mismo alto; nada se sale ni se corta; Casa al 66,7 % y lisa, Gustitos llena y rayada; «te pasaste» en negrita; dorado y violeta de día y de noche; celestes como las de las hojas (6m.2 c); con el PRO prendido, la misma hoja menos el botón; `shPro()` igual que la fila; el estilo igual al de las cajitas de `#bgCard` (sin contar el fondo) |
| e02-no-botones | sin `button`, `a`, `[role=button]`, `[data-action]`, `[tabindex]` ni `[onclick]`; sin «›»; Tab no entra al ejemplo; tocar (clic y toque) las cajitas, «Un ejemplo» y la frase no cambia nada: la hoja abierta es la misma, localStorage, `S` y el historial también |
| e03-de-fabrica | grupos con otro nombre, otro color y otros montos, con gastos (PRO prendido, apagado y sin `S.pro`): el ejemplo sigue diciendo Casa y Gustitos, ₡100,000, «de ₡300,000», −₡8,900 y «te pasaste», con dorado y violeta. Control: la tarjeta de la persona sí dice «Mi rancho» y «Antojos» |
| e04-moneda | con `$`: $200, «de $600», −$18 (a mano); con ₡, los de arriba (a mano); con €, £ y MX$, `money(200)`, `money(600)` y −`money(18)`; el «−» es U+2212 y no hay «-» ni «–» |
| e05-nombres | `pp_ex_t` y `pp_ex_n` como la tabla de 6ag.1; `pp_ex_n` armada con `g_casa`, `pf_g_com`, `pf_g_pas`, `g_familia` y `pf_g_gus` del diccionario (ES y EN); la frase en pantalla; los nombres de las cajitas; paridad de claves |

Todos: sin errores de consola ni de página.

## Ambiguo (no lo inventa la prueba; lo decide Wilmer)

- **«Lado a lado» a 320 px.** 6ag dice «dos cajitas de ejemplo, lado a lado, iguales a las de la tarjeta», sin ancho. 6m.2 dice que toda pareja de cajitas va en columna debajo de 360 px, y las de la tarjeta lo hacen. La v7.88 las pone en columna a 320 (Casa arriba, del mismo ancho y alto). La prueba exige lado a lado a 390 y 440 y, a 320, acepta las dos formas; `info_menos_de_360` dice cuál salió.
- **«Iguales a las de la tarjeta» y el fondo.** En `#bgCard` las cajitas son de papel; en la hoja, celestes. 6m.2 c pone celestes las cajitas de las hojas, y la foto de P2 que eligió Wilmer las trae celestes. La prueba compara todo menos el fondo y exige el celeste de `--accent-soft`.

## Mutantes (la prueba tiene que poder fallar)

Cada uno es una copia de la v7.88 con un error a propósito en el ejemplo (`mutantes.sh <nombre> '<js>'`). El guion se pega antes de `</body>` de la copia y cambia el DOM de la hoja cuando se abre; no toca `shPro`.

Se corrió con la v7.88 de `proto/v788` (1b07b0fe). Los 16 mueren; ninguno queda vivo.

| # | El error | Guion (lo que se pega; `c` es el contenedor, `k` las dos cajitas, `sh` la hoja) | Lo que lo atrapa |
|---|---|---|---|
| M01-boton | las cajitas son `button` | `k.forEach(x=>{const b=document.createElement('button');b.className=x.className;b.innerHTML=x.innerHTML;x.replaceWith(b)})` | e01 (`lector_no_lo_lee_como_boton`), e02 (`sin_botones_ni_tabindex`, `tab_no_entra_al_ejemplo`) |
| M02-sin-escalar | con otra moneda, los montos de colones sin dividir entre 500 ($100,000) | `if(S.cur!=='₡'){k[0].querySelector('.num').textContent=money(100000);k[1].querySelector('.num').textContent='−'+money(8900);k[0].querySelector('.sub').firstChild.textContent='de '+money(300000)}` | e04 (no encuentra las cajitas con $200 y −$18) |
| M03-nombres-propios | el nombre de la cajita es el del grupo de la persona | `const g=id=>((S.pro&&S.pro.grp)\|\|[]).find(x=>x.id===id);[['casa',0],['gustos',1]].forEach(([id,i])=>{const x=g(id);if(x&&x.n){const e=k[i].querySelector('.eyebrow');e.lastChild.textContent=x.n}})` | e03 (`casa_nombre`, `gustitos_nombre`, `no_dice_mis_nombres`) |
| M04-colores-propios | el color es el del grupo de la persona | `const g=id=>((S.pro&&S.pro.grp)\|\|[]).find(x=>x.id===id);[['casa',0],['gustos',1]].forEach(([id,i])=>{const x=g(id);if(x&&x.c)k[i].querySelectorAll('[style*="--c"]').forEach(e=>e.style.setProperty('--c','var(--g-'+x.c+')'))})` | e03 (`casa_color_dorado`, `gustitos_color_violeta`, `puntito_de_fabrica`) |
| M05-guion | «-» (U+002D) en vez de «−» | `const n=k[1].querySelector('.num');n.textContent=n.textContent.replace('−','-')` | e01 a e05 |
| M06-tabindex | `tabindex="0"` en las cajitas | `k.forEach(x=>x.setAttribute('tabindex','0'))` | e02 (`sin_botones_ni_tabindex`, `tab_no_entra_al_ejemplo`) |
| M07-flechita | «›» en cada cajita | `k.forEach(x=>{const s=document.createElement('span');s.className='chev';s.setAttribute('aria-hidden','true');s.textContent='›';x.appendChild(s)})` | e01, e03, e04 (`casa_de`, `gustitos_te_pasaste`), e02 (`sin_flechita`) |
| M08-alto-distinto | Gustitos 24 px más alta | `k[1].style.paddingBottom='24px'` | e01 (`mismo_alto`) |
| M09-tocar-abre | tocar una cajita abre la hoja de lo básico | `k.forEach(x=>x.addEventListener('click',()=>{try{shEss()}catch(e){}}))` | e02 (`tocar_no_cambia_nada`, `la_hoja_sigue_abierta`) |
| M10-sin-rayas | la barrita de Gustitos sin rayas | `const b=k[1].querySelector('.bg-b');if(b)b.classList.remove('over')` | e01, e03, e04 (`gustitos_barrita_rayada`) |
| M11-frase-despues-del-precio | `pp_ex_n` debajo del precio | `const n=sh.querySelector('.pro-ex-n'),p=sh.querySelector('.pf-price');if(n&&p)p.after(n)` | e01, e03, e04 (`orden_n_precio`; e01 también `lector_en_orden`) |
| M12-tocar-guarda | tocar una cajita guarda algo en S | `k.forEach(x=>x.addEventListener('click',()=>{S.pro=S.pro\|\|{};S.pro.visto=(S.pro.visto\|\|0)+1;save(true)}))` | e02 (`tocar_no_cambia_nada`) |
| M13-oculto-al-lector | el ejemplo con `aria-hidden` | `c.setAttribute('aria-hidden','true')` | e01, e03, e04 (`*_se_lee_con_el_lector`; e01 también `lector_en_orden`) |
| M14-en-columna | las cajitas en columna también a 390 y 440 | `c.style.gridTemplateColumns='minmax(0,1fr)'` | e01, e03, e04 (`lado_a_lado`) |
| M15-sin-negrita | «te pasaste» sin negrita | `const b=k[1].querySelector('.sub b');if(b){const s=document.createElement('span');s.textContent=b.textContent;b.replaceWith(s)}` | e01, e03, e04 (`te_pasaste_en_negrita`) |
| M16-casa-llena | la barrita de Casa llena | `const i=k[0].querySelector('.bg-b i');if(i)i.style.width='100%'` | e01, e03, e04 (`casa_barrita_66_7`) |

## Pruebas viejas que miran la hoja del PRO

Se corrieron con la v7.87 y con la v7.88, y salen iguales:
- `v787/gratis.py` g09 y g10: pasan.
- `v770/t70-c01.py`, `v770/t70-c03.py` y `v780/c12-textos.py`: pasan.
- `v766/t66-semana.py` falla igual con las dos (`ok_es_con_consejo`, `ok_en_con_consejo`). Viene de antes y no es por el ejemplo.

Ninguna cambia a propósito por el ejemplo.

## No comprobado

No se probó en iPhone ni en Safari (WebKit no está en el contenedor). Solo se probó con Chromium y la letra que haya. Corré también con `FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`.
