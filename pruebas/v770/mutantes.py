"""mutantes.py · cada prueba de la v7.70 «PRO» (spec 6q) tiene que agarrar su mutante (como v766/mutantes.py).

Cada mutante es un cambio chico en una copia de app/ (el texto viejo aparece una sola vez, regla 4); se corre la prueba que lo tiene que agarrar con
APP=la copia y se espera que FALLE. Si un mutante pasa, la prueba no mide lo que dice. Las escribió quien construye (regla 12: se dice aquí y en _v770.py).

Uso (desde pruebas/):  CHROME=... python v770/mutantes.py            todos
                       CHROME=... python v770/mutantes.py m01,m07    algunos
                       N=40 limita los escenarios al azar (por defecto 40 aquí)
Imprime un JSON por mutante ({mutante, prueba, falla, fallan, segundos}) y al final el resumen; termina con assert (todos tienen que fallar).
Desde el 30 nov (Revisión, revision/2026-11-30-siete-filas/INFORME.md, K134): antes de los mutantes corre cada prueba una vez SIN mutante. Un mutante
cuenta como agarrado solo si hace fallar una clave que pasa sin él (o si la prueba se cae con él y no sin él). Si la prueba ya se cae sin mutante, o
ya falla y el mutante no rompe ninguna clave que pasaba, sale «no se puede medir» (falla: None), y el assert del final también lo cuenta.
"""
import json, os, shutil, subprocess, sys, tempfile, time

AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app'))
RUNNER = os.path.join(AQUI, '..', 'v770test.py')

# K226 (Revisión, revision/2026-11-30-k198-high/INFORME.md punto 2): mutantes que su prueba de v770 no agarra y sí agarra otra, medida a mano.
# No entran en «no_agarrados»: salen en «lo_agarra_otra» con la prueba y la medida. Este archivo no corre esas pruebas; si cambia la app, hay que medir otra vez.
LO_AGARRA_OTRA = {
    'm10': 'v7116/k040_quincena.py con SOLO=k040_saltos y V115= la v7.115 congelada (a6787f8f): falla ok_control_adelanto_vence5_31oct_300000_0 (Revisión, 30 nov)',
    'm11': 'v7116/e2_pagos_distintos.py: pasa en la punta y falla con m11, «pagar ₡1 de más no muestra el aviso» (Constructor, 30 nov, app c01adf0d; lo decía fdb993ac)',
}
# m46: desde K226 lo agarra su prueba, t70-c01, con un estado del 10 oct (ok_*_quin_1a15, 4 claves); también gratis.py (g03, g04, g05 y g11, Revisión).

# (id, prueba que lo agarra, qué rompe, [(texto viejo, texto nuevo)])
MUTANTES = [
    ('m09', 't70-r10', 'N6 · sin deudas con saldo, dA = 0 (M50)',
     [("let w=0,prev=0;if(p.debt>0){", "let w=0,prev=0;if(p.debt>0&&p.live){")]),   # K134 (24 nov): el bloque de w ahora abre con prev (6bw.3); mismo corte: sin deudas con saldo no cuenta nada
    ('m11', 't70-r10', 'N6 · K5: en una fila pagada, plan = lo pagado',
     [("paidTotal:paidR[i],part:0,target:false,clears:false,plan};", "paidTotal:paidR[i],part:0,target:false,clears:false,plan:paidR[i]};")]),
    ('m12', 't70-r10', 'N6 · el ahorro en la primera quincena',
     [("s1=e1+dA+y1,s2=e2+dB+y2+p.fund,", "s1=e1+dA+y1+p.fund,s2=e2+dB+y2,")]),
    ('m13', 't70-r10', 'N6 · a sin redondear',
     [("const a1=Math.min(Math.round(P.q.a),inc),", "const a1=Math.min(P.q.a,inc),")]),
    ('m14', 't70-r10', 'N6 · la mitad de lo básico hacia arriba en la primera',
     [("e1=Math.floor(p.ess/2),", "e1=Math.ceil(p.ess/2),")]),
    ('m15', 't70-r10b', 'N7 · el 15 cuenta como de la segunda',
     [("h=+hoy.slice(8,10)<=15?1:2,", "h=+hoy.slice(8,10)<15?1:2,")]),
    ('m17', 't70-r10b', 'N9 · «Pasá» siempre con el plan (sin q1\' hasta el 15, P3 2 B)',
     [("move=pl(q1p,q2p)", "move=pl(q1,q2)")]),   # K134 (24 nov): desde 6ad.2 (Wil, 1 nov, «A: usar la cajita») la frase siempre usa las cajitas; el mutante sigue siendo «Pasá… con el plan»
    ('m18', 't70-r10b', 'N10 · «no alcanza» aunque salga «Pasá» (cajitas 12 A)',
     [("short=h===1&&move==null&&qh>=0", "short=h===1&&qh>=0")]),   # K134 (24 nov): el texto de 6an.6 trae h===1 y q2p; se quita lo mismo: move==null
    ('m26', 't70-r01', 'R1/R16 · un monto con decimales cuenta',
     [("Number.isInteger(x.a)&&x.a>=1&&x.a<1e12", "typeof x.a==='number'&&x.a>=1&&x.a<1e12")]),
    ('m29', 't70-r02', 'R2 · el número de antes de la marca primero (M2)',
     [("let v=w==='colon'||w==='col'?null:proAfter(s,i+L);if(v==null)v=proBefore(s,i);", "let v=proBefore(s,i);if(v==null&&w!=='colon'&&w!=='col')v=proAfter(s,i+L);")]),   # K134 (24 nov): «col» se sumó a «colon»
    ('m30', 't70-r02', 'R2 · «colon» con el número de después (M3)',
     [("let v=w==='colon'||w==='col'?null:proAfter(s,i+L);", "let v=proAfter(s,i+L);")]),   # K134 (24 nov): «col» se sumó a «colon»
    ('m31', 't70-r02', 'R2 · el número puede ir pegado a «/» o «:» (M4)',
     [("function proBad(c){return proLetter(c)||c==='/'||c===':'||c==='-';}", "function proBad(c){return proLetter(c)||c==='-';}")]),
    ('m32', 't70-r02', 'R2 · Math.floor en vez de Math.round (M5)',
     [("const a=Math.round(numS(v.replace(", "const a=Math.floor(numS(v.replace(")]),
    ('m33', 't70-r02', 'R2/R16 · tope 10¹³ (M7)',
     [("return a>=1&&a<1e12?a:0;}", "return a>=1&&a<1e13?a:0;}")]),
    ('m34', 't70-r02', 'R2 · el comercio no corta en « el {número}»',
     [("const e=/ el \\d/i.exec(r);", "const e=null;")]),
    ('m37', 't70-r14', 'H8 · «Datos de ejemplo» no pregunta aunque haya gastos',
     [("if(S.demoSig===dataSig()&&!proList().length)go();", "if(S.demoSig===dataSig())go();")]),
    ('m39', 't70-p8', 'P8 · el sticker sin margen (fundMonths() >= 3)',
     [("{id:'fund3',g:'cushion',done:()=>fundStep(3),", "{id:'fund3',g:'cushion',done:()=>fundMonths()>=3,")]),
    ('m41', 't70-p8', 'P8 · «Siguiente paso» sin margen',
     [("if(goal>0&&f>=goal-.005)line=t('sav_goal_done');", "if(goal>0&&f>=goal)line=t('sav_goal_done');")]),
    ('m42', 't70-p6', 'P6 · las cajitas con número aunque no se anote',
     [("setN('ypB',bad||over?'—':money(kV));", "setN('ypB',bad?'—':money(kV));")]),   # K134 (24 nov): el monto se llama kV desde la v7.109 (Revisión B4)
    ('m43', 't70-p6', 'P6 · la frase «Sin intereses…» sigue',
     [("payIntText(d,r):over?'':t(ty==='cuotas'?'pay_hint_cuo':'pay_hint');", "payIntText(d,r):t(ty==='cuotas'?'pay_hint_cuo':'pay_hint');")]),
    ('m46', 't70-c01', 'N7 · la cajita de hoy sin restar lo anotado',
     [("const v=Q.h===1?Q.q1p+Math.min(0,Q.q2p):leftNow();", "const v=Q.h===1?Q.q1+Math.min(0,Q.q2p):leftNow();")]),   # K134 (24 nov): desde 6an (v7.95) la quincena de hoy es una cajita (#pfQNow); el mutante: del 1 al 15 sin restar lo anotado (q1 en vez de q1')
    ('m47', 't70-c02', 'regla 6 · el comercio sin esc() en el título de la hoja del gasto',
     [("openSheet(`<h3>${x.m?esc(x.m):pfKName(x.k)}</h3>", "openSheet(`<h3>${x.m?x.m:pfKName(x.k)}</h3>")]),
    ('m48', 't70-c02', 'R2 · el grupo no viene marcado con el del último gasto del comercio',
     [("x=proAdd(a,proLastK(m),m,'pegado');", "x=proAdd(a,'',m,'pegado');")]),
    ('m49', 't70-c02', 'R11 · «Quitar» sin preguntar',
     [("ask(t('pp_rm_q',{amount:money(x.a)}),t('remove_short'),true).then(y=>{if(!y)return;", "Promise.resolve(true).then(y=>{if(!y)return;")]),
    ('m50', 't70-c03', '70-Q11 · la quincena guarda aunque sea lo de todo el mes o más',
     [("if(!(v>0&&v<inc)){if(f){f.classList.remove('shake');", "if(!(v>0)){if(f){f.classList.remove('shake');")]),
    ('m51', 't70-c03', '6q.4 10 · sin la cuarta cajita «Del 1 al 15»',
     [("${qa!=null?mxRun(t('pp_q1'),money(qa)):''}", "")]),   # K134 (24 nov): desde 6ba.9 1 d (v7.101) «Del 1 al 15» es una fila (mxRun), no una cajita
    # de la revisión de la matemática del 21 oct (C1: los 6 que ninguna prueba agarraba; el texto de cada uno es el de hacer_mutantes70.py del revisor)
    ('c1m28c', 't70-r10', 'N6 · y1 = ⌈yr ÷ 2⌉ (M28c)',
     [("y1=Math.floor(p.yr/2)", "y1=Math.ceil(p.yr/2)")]),
    ('c1m41', 't70-r10b', 'N8 · la hoja de la quincena con «Pasá…» del plan (M41)',
     [("const ph=pfQPhrase(Q);openSheet(", "const ph=pfQPhrase({move:(Q.q1<0&&Q.q2>=-Q.q1?-Q.q1:Q.q2<0&&Q.q1>=-Q.q2?-Q.q2:null),short:Q.short});openSheet(")]),
    ('c1m42', 't70-r10b', '70-Q21 · «desde el 16» en la primera quincena (M42)',
     [('<div class="eyebrow">${t(k===1?\'pp_q1\':\'pp_q2\')}</div>', '<div class="eyebrow">${t(k===1?\'pp_q1\':\'pp_q2\')} · ${t(k===1?\'pf_q_since_16\':\'pf_q_since_1\')}</div>')]),   # K134 (24 nov): «desde el 1 / desde el 16» salió de la hoja con 6ad.3 y t70-r10b mide que no esté (sin_desde); el mutante la vuelve a poner, cruzada como M42
    ('m52', 't70-c04', '23 A · la frase del ✓ sigue en «Tu mes»',
     [("${pro?pfMonthExtra():''}</section>`;", "${pro?pfMonthExtra():''}<p class=hint>${t('mn_o_hint')}</p></section>`;")]),
    ('c06pad', 't70-c06', '25 B · el rótulo de una palabra no baja al último renglón del otro («Spent» a 31 px)',
     [("if(d>.5&&eyeLines(e)<m)e.style.paddingTop=d+'px';", "")]),

    # ----- v7.80 (spec 6u): la cuenta de lo gastado (B4 a B7) y bgState; r05 y c01 los tienen que agarrar. Cada texto viejo aparece una vez en app/index.html
    ('b03', 't70-r05', 'B7 · G sin lo de «Otros»',
     [("G:card?Math.max(0,Sg-M)+O:0,", "G:card?Math.max(0,Sg-M):0,")]),   # K134 (24 nov): desde 6ad.2 (v7.87) G cuenta con la tarjeta (card), no solo con grupos (ok)
    ('b03c', 't70-c01', 'B7 · G sin lo de «Otros» (la fila de G, «Lo que te queda» y el total)',
     [("G:card?Math.max(0,Sg-M)+O:0,", "G:card?Math.max(0,Sg-M):0,")]),   # K134 (24 nov): desde 6ad.2 (v7.87) G cuenta con la tarjeta (card), no solo con grupos (ok)
    ('b04', 't70-r05', 'B4 · el período empieza el día después del día de pago',
     [("const s=bgSums(localISO(paydays().last),fin||localISO())", "const s=bgSums(localISO(new Date(paydays().last.getTime()+864e5)),fin||localISO())")]),   # K134 (24 nov): el fin del período es fin||hoy desde 6ad.2 nota E
    ('b04b', 't70-r12', 'B4 · el período empieza el día después del día de pago',
     [("const s=bgSums(localISO(paydays().last),fin||localISO())", "const s=bgSums(localISO(new Date(paydays().last.getTime()+864e5)),fin||localISO())")]),   # K134 (24 nov): el fin del período es fin||hoy desde 6ad.2 nota E
    ('b05', 't70-r05', 'B7 · G = (Sg − M) + O, sin el máx: lo que sobra de lo básico resta',
     [("G:card?Math.max(0,Sg-M)+O:0,", "G:card?(Sg-M)+O:0,")]),   # K134 (24 nov): G con card (6ad.2)
    ('b06', 't70-r05', 'B6 · X = M − Sg − O (Otros baja también las cajitas)',
     [("X:M-Sg,", "X:M-Sg-O,")]),
    ('b06c', 't70-c01', 'B6 · X = M − Sg − O (Otros baja también las cajitas)',
     [("X:M-Sg,", "X:M-Sg-O,")]),
    ('b07', 't70-r05', 'B1d · G también sin cajitas (sin grupos o con montos que no suman)',
     [("G:card?Math.max(0,Sg-M)+O:0,", "G:ok?Math.max(0,Sg-M)+O:0,")]),   # K134 (24 nov): lo que este mutante hacía (G sin grupos) es la regla desde 6ad.2 (Wil, 1 nov 00:17:46Z); se invierte: G solo con grupos, la regla de antes, tiene que fallar
    ('b07c', 't70-c01', 'B1d · G también sin cajitas (sin grupos o con montos que no suman)',
     [("G:card?Math.max(0,Sg-M)+O:0,", "G:ok?Math.max(0,Sg-M)+O:0,")]),   # K134 (24 nov): lo que este mutante hacía (G sin grupos) es la regla desde 6ad.2 (Wil, 1 nov 00:17:46Z); se invierte: G solo con grupos, la regla de antes, tiene que fallar
    ('b09', 't70-r12', 'B7 · «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b09r', 't70-r14', 'B7 · «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b09c', 't70-c01', 'B7 · «Lo que te queda» y «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b11', 't70-c01', 'B7/80-Q1 · el total de «Tu mes» sin restar G',
     [("<span class=\"amt\">${LN>=0?pfSigned(LN):money(-LN)}</span>", "<span class=\"amt\">${LN>=0?pfSigned(freeCash()):money(-LN)}</span>")]),   # K134 (24 nov): la condición es LN>=0 desde 6ad
    ('b12', 't70-c01', 'B6 · la barra grande pasa de 100 %',
     [("function bgPct(n,d){return d>0?Math.max(0,Math.min(100,n/d*100)):100;}", "function bgPct(n,d){return d>0?Math.max(0,n/d*100):100;}")]),
    ('b13', 't70-c01', 'D5 · «te pasaste» sin negrita',
     [("sub=g.a>0?(g.r<0?`<b>${t('bg_over')}</b>`", "sub=g.a>0?(g.r<0?`${t('bg_over')}`"), ("`<b data-k=\"bg_over\">${t('bg_over')}</b>`", "`<span data-k=\"bg_over\">${t('bg_over')}</span>`")]),   # K134 (24 nov): dos lugares: la cajita (bgCaj) y la fila de la hoja de la fila 35 (capa 52); la tercera es el ejemplo de la hoja del PRO, sin entrada desde 6v8.45
    # ----- B3 (los k): r01, r02, c02
    ('b01', 't70-r01', 'B3 · un gasto con cualquier k cuenta',
     [("PRO_K.includes(x.k)&&", "true&&")]),
    ('b02', 't70-r01', 'B3 · un archivo viejo no se pasa a los grupos nuevos (com, pas, rec, gus)',
     [("p.g.map(bgMigX).filter(proOk)", "p.g.filter(proOk)")]),
    ('b19', 't70-r02', 'B3 · sin uno igual, el grupo que viene marcado no es «Otros»',
     [("return 'otros';} /* v7.80 · sin uno igual", "return 'gustos';} /* v7.80 · sin uno igual")]),
    ('b14', 't70-c02', '6u.3 · tocar el grupo marcado no lo deja en «Otros»',
     [("x.k=x.k===k?'otros':k;", "x.k=k;")]),
    # ----- B1c y 6u.4: r14, c03
    ('b08', 't70-r14', 'B1c · cargar un ejemplo borra los nombres de los grupos',
     [("if(pg)S.pro.grp=pg;}", "if(pg)S.pro.grp=pg.map(g=>({id:g.id,n:'',a:0,c:g.c}));}")]),   # K134 (24 nov): el comentario de 6u B1c quedó después del de 6ad.6
    ('m36', 't70-r14', 'R14 · cargar un ejemplo deja los gastos',
     [("po=proOn(),pg=S.pro", "po=proOn(),g0=proList(),pg=S.pro"), ("S.pro={on:po,g:[],q:{on:false,a:0}};if(pg)", "S.pro={on:po,g:g0,q:{on:false,a:0}};if(pg)")]),   # K134 (24 nov): desde 6ad.6 pg no depende de po y on es po
    ('b20', 't70-c03', '6u.4 5 · al activar el PRO no se abre «Cuánto va a cada grupo»',
     [("    P.on = true;", "    P.on = true; if (!was && pfReady() && !bgState().ok) setTimeout(shBgSplit, 80);")]),   # K134 (24 nov): Sin PRO (6v8.45, Wil 19 nov 23:26Z): ya no hay «Activar»; el PRO se prende solo y sin abrir hojas (capa 69). El mutante es el de antes al revés: prenderlo abre «Cuánto va a cada grupo»; t70-c03 ok_prendido_solo tiene que fallar
    ('b21', 't70-c03', '6u.4 6 / 80-Q5 · con el PRO, «Lo básico» sigue abriendo su hoja y no lleva a la tarjeta',
     [("if ((el.dataset.action === 'ess' || el.dataset.action === 'bg-go' || el.dataset.scroll === 'bgCard') && typeof pfReady === 'function' && pfReady()) {", "if ((el.dataset.action === 'bg-go' || el.dataset.scroll === 'bgCard') && typeof pfReady === 'function' && pfReady()) {")]),   # K134 (24 nov): con la fila 35 (capa 52) el toque de «Lo básico» lo toma la capa antes que la app («case 'ess'» ya no se alcanza); el mutante quita «ess» de la capa: «Lo básico» vuelve a bajar a la tarjeta escondida y no abre su hoja
    # ----- la quincena (R10, N6 y B9): r10, r10b
    ('m10', 't70-r10', 'N6 · la parte del plan también sin deudas con saldo (M53)',
     [("w+=(p.live&&!x.d.gone?", "w+=(!x.d.gone?")]),   # K134 (24 nov): la parte del plan ahora es pagada/pendiente (v7.109 M2); se quita lo mismo: p.live. t70-r10 NO lo agarra (24 nov, N=40); SÍ lo agarra v7116/k040_quincena.py (k040_saltos, ok_control_adelanto_vence5_31oct_300000_0: un adelanto), que pasa con la app sin tocar
    ('b15', 't70-r10b', 'B9 · Gh = Sgh + Oh (lo de los grupos entero, sin el máx de eh)',
     [("Gh=bgState().G", "Gh=bgState().Sg+bgState().O")]),   # K134 (24 nov): desde 6ad.2 (Wil, 1 nov 00:17:46Z, «Sí, que sumen siempre igual») Gh = G de «Lo que te queda»; los cuatro de B9 se ponen en ese lugar: aquí, sin el máx
    ('b16', 't70-r10b', 'B9/B1d · la de hoy resta aunque no haya grupos guardados',
     [("Gh=bgState().G", "Gh=Math.max(0,Bh-eh)+Qh")]),   # K134 (24 nov): Gh con la fórmula de B9 (contra la mitad de lo básico) en vez de G
    ('b17', 't70-r10b', 'B9 · la de hoy sin lo de «Otros»',
     [("Gh=bgState().G", "Gh=bgState().G-bgState().O")]),   # K134 (24 nov): Gh sin lo de «Otros»
    ('b18', 't70-r10b', 'B9 · la de hoy cuenta Gustitos entero (como en 6q) y no contra la mitad de lo básico',
     [("Gh=bgState().G", "Gh=Math.max(0,Bh-bs.gustos-eh)+Qh+bs.gustos")]),   # K134 (24 nov): Gh con Gustitos entero (6q)
    # ----- las pantallas de 6u.4: c05
    ('b23', 't70-c05', '6u.4 1 · la tarjeta de lo básico en una sola columna',
     [("#sheet .tp-rows .row-btn{width:100%}", "#sheet .tp-rows .row-btn{width:100%}#sheet .tp-rows{display:grid;grid-template-columns:1fr 1fr}")]),   # K134 (24 nov): fila 35: la tarjeta salió de Tu plata y sus seis son filas en la hoja «Lo básico»; el mutante las pone en dos columnas
    ('b24', 't70-t01', '6u.3 · el consejo de Tu plata con el PRO sigue hablando de la semana',
     [("I18N.es.pp_ct_mn1_b = 'Es lo que te llega, menos lo que sale.", "I18N.es.pp_ct_mn1_b = 'Es lo que te llega, y cuánto es por semana con lo que anotaste.")]),  # desde 6v8.69 la frase vive en la capa 95 (arreglo de Revisión, 24 nov: el texto una sola vez)

]

# K134 (24 nov): mutantes cuyo código ya no existe y que su prueba ya declaró fuera; no se corren, se listan en el resumen con el porqué.
RETIRADOS = [
    ('m08', 't70-r10', 'N6 · sin mín(debt, …) (M29)',
     'no es equivalente (Revisión, 24 nov: cambia «Esta quincena» en 7 de 300 estados), pero desde 6bw.3 ninguna prueba de v770 lo agarra (tampoco g05, c10, k001 ni t09: revision/2026-11-24-d832/ANEXO-m08.md). Lo agarra v8/quincena-da.cjs con MUTANTE=1, que aplica este mismo cambio (24 de 48); este archivo solo corre v770test, por eso sale de aquí'),
    ('b22', 't70-r10b', 'N7 · la de hoy cuenta desde el día de pago si es después del 1 o el 16 (no desde I)',
     'equivalente (Revisión, 24 nov, informe revision/2026-11-24-d832): solo cambia Bh y Qh de proQuin, y nadie los lee (grep de .Bh, .Qh y de su desestructuración en app/index.html: 0); desde 6ad.2 la cajita de hoy usa Gh=bgState().G'),
    ('m40', 't70-p8', 'P8 · la tira sin margen («faltan ₡1»)',
     'la tira y achMissText salieron con K069; t70-p8 lo dice en su encabezado («m40 medía la tira eliminada: ya no aplica») y sigue agarrando m39 y m41'),
]


def aplicar(src, pares):
    s = open(src, encoding='utf-8').read()
    for a, b in pares:
        n = s.count(a)
        if n != 1:
            return None, f'el texto viejo aparece {n} veces: {a[:90]!r}'
        s = s.replace(a, b, 1)
    return s, None


def correr(app_dir, prueba):
    """Corre una prueba de v770test.py con APP=app_dir. Devuelve (returncode, fallan, claves) con claves = {clave: valor} del caso, o None si no salió."""
    env = dict(os.environ, APP=app_dir, SOLO=prueba, N=os.environ.get('N', '40'))
    p = subprocess.run([sys.executable, RUNNER], env=env, capture_output=True, text=True, cwd=os.path.dirname(RUNNER))
    fallan = None
    for l in p.stdout.splitlines()[::-1]:
        if l.startswith('{"resumen"'):
            fallan = json.loads(l).get('fallan'); break
    claves = None
    dec = json.JSONDecoder(); i = 0; txt = p.stdout
    while True:
        j = txt.find('{', i)
        if j < 0:
            break
        try:
            d, k = dec.raw_decode(txt, j)
        except Exception:
            i = j + 1; continue
        i = k
        if isinstance(d, dict) and d.get('caso') == prueba:
            claves = {kk: v for kk, v in d.items() if kk.startswith('ok_') or kk.startswith('errores')}
    return p.returncode, fallan, claves


def malas(claves):
    return set(kk for kk, v in claves.items() if (kk.startswith('ok_') and v is False) or (kk.startswith('errores') and v))


def main():
    pedidos = set(x.strip() for x in (sys.argv[1] if len(sys.argv) > 1 else '').split(',') if x.strip())
    lista = [m for m in MUTANTES if not pedidos or m[0] in pedidos]
    res = []
    base = {}   # prueba -> (returncode, fallan, claves) sin mutante, en la app de APP
    for _, prueba, _, _ in lista:
        if prueba not in base:
            t0 = time.time(); base[prueba] = correr(APP, prueba)
            rc, _, cl = base[prueba]   # _ = las que fallan según el resumen
            print(json.dumps({'sin_mutante': prueba, 'pasa': rc == 0 and not (_ and prueba in _) and cl is not None and not malas(cl), 'se_cae': cl is None,
                              'claves_que_fallan': sorted(malas(cl))[:12] if cl is not None else None, 'segundos': round(time.time() - t0)}, ensure_ascii=False)); sys.stdout.flush()
    for mid, prueba, que, pares in lista:
        t0 = time.time()
        tmp = tempfile.mkdtemp(prefix='mut770-')
        dst = os.path.join(tmp, 'app')
        shutil.copytree(APP, dst)
        s, err = aplicar(os.path.join(APP, 'index.html'), pares)
        if err:
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': None, 'error': err}
        else:
            open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
            rc, fallan, cl = correr(dst, prueba)
            brc, bfallan, bcl = base[prueba]
            base_falla = brc != 0 or bool(bfallan and prueba in bfallan) or (bcl is not None and bool(malas(bcl)))
            nuevas = sorted(kk for kk in malas(cl) if kk in bcl and kk not in malas(bcl)) if (cl is not None and bcl is not None) else []
            if bcl is None:
                falla, por = None, 'no se puede medir: la prueba se cae sin el mutante'
            elif nuevas:
                falla, por = True, None
            elif base_falla:
                falla, por = None, 'no se puede medir: la prueba ya falla sin el mutante y el mutante no rompe ninguna clave que pasaba'
            elif rc != 0 and bool(fallan and prueba in fallan):
                falla, por = True, ('la prueba se cae con el mutante y no sin él' if cl is None else 'falla por un conteo o un error, no por una clave ok_')
            else:
                falla, por = False, None
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': falla, 'fallan': fallan,
                 'lo_que_agarra': nuevas[:12]}
            if por:
                r['por_que'] = por
        r['segundos'] = round(time.time() - t0)
        shutil.rmtree(tmp, ignore_errors=True)
        print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush()
        res.append(r)
    for r in res:
        if r.get('falla') is False and r['mutante'] in LO_AGARRA_OTRA:
            r['lo_agarra_otra'] = LO_AGARRA_OTRA[r['mutante']]
    otra = [r['mutante'] for r in res if r.get('lo_agarra_otra')]
    malos = [r['mutante'] for r in res if r.get('falla') is False and not r.get('lo_agarra_otra')]
    sin_medir = [r['mutante'] for r in res if r.get('falla') is None]
    print(json.dumps({'resumen': 'mutantes v770', 'total': len(res), 'agarrados': len(res) - len(malos) - len(sin_medir) - len(otra), 'no_agarrados': malos, 'lo_agarra_otra': {m: LO_AGARRA_OTRA[m] for m in otra}, 'no_se_puede_medir': sin_medir, 'retirados': [{'mutante': r[0], 'prueba': r[1], 'que': r[2], 'por_que': r[3]} for r in RETIRADOS]}, ensure_ascii=False))
    assert not malos and not sin_medir, 'mutantes que ninguna prueba agarra: ' + ', '.join(malos) + ' · no se pueden medir: ' + ', '.join(sin_medir)


if __name__ == '__main__':
    main()
