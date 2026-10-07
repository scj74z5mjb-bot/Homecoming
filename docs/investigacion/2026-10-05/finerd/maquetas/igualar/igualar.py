# Igualar F1, F2 y F3 (6 oct): mismas dos cajitas, misma frase de horas, misma píldora, misma regla de altura, sobres de F2 en F3.
# Lee SP/bak-igualar/F{n}-index.html (las copias de antes) y escribe SP/maq-F{n}/app/index.html.
# Cada texto a reemplazar tiene que aparecer una sola vez (regla 4); si no, para. Nunca imprime la línea const WEBP=.
import sys, os, re
SP = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
class Ed:
    def __init__(s, m):
        s.m = m; s.t = open(f'{SP}/bak-igualar/{m}-index.html', encoding='utf-8').read(); s.n = 0
    def rep(s, old, new, label):
        c = s.t.count(old)
        assert c == 1, f'{s.m} · {label}: aparece {c} veces (tiene que ser 1)'
        s.t = s.t.replace(old, new); s.n += 1
    def between(s, a, b, new, label):
        assert s.t.count(a) == 1, f'{s.m} · {label}: inicio aparece {s.t.count(a)} veces'
        i = s.t.index(a); j = s.t.index(b, i); assert j > i, f'{s.m} · {label}: fin antes del inicio'
        assert s.t.count(b, i) >= 1
        s.t = s.t[:i] + new + s.t[j + len(b):]; s.n += 1
    def save(s):
        open(f'{SP}/maq-{s.m}/app/index.html', 'w', encoding='utf-8').write(s.t)
        print(s.m, 'ediciones:', s.n)

def grab(txt, a, b):
    assert txt.count(a) == 1 and txt.count(b) == 1, (a, txt.count(a), b, txt.count(b))
    i = txt.index(a); j = txt.index(b) + len(b); return txt[i:j]

# ---------- textos comunes ----------
I18N_ES = 'hrs_left:"Te faltan {hours} horas de trabajo para salir", hrs_left_1:"Te falta {hours} hora de trabajo para salir", '
I18N_EN = 'hrs_left:"You have {hours} hours of work left to get out of debt", hrs_left_1:"You have {hours} hour of work left to get out of debt", '

# ---------- «Más abajo» (spec 6l D2): se va sola a los 6,5 s y no vuelve en esa pantalla ----------
CUE_OLD1 = "function cueCheck(){const c=$('moreCue');if(!c)return;const off=()=>{c.hidden=true;c.style.visibility='';};if(tourI>=0||sheetOpen()||askOpen()||window.scrollY>24)return off();"
CUE_NEW1 = ("/* spec 6l D2 · «Más abajo» se va sola a los 6,5 s y no vuelve en esa pantalla. El reloj cuenta desde la primera vez que sale en esa pantalla; bajar y subir no lo reinicia; si un render deja la misma pestaña (tema, idioma, otro teléfono) sigue el mismo reloj; al salir de la pantalla y volver, cuenta de nuevo. Con una hoja abierta que se cumple, al cerrarla ya no sale. */\n"
 "var cueK='',cueGone=false,cueArm=null;\n"
 "function cueKey(){return String(tab)+(onb()?'|onb'+onbStep:'')+(wiz?'|wiz'+wiz.step:'');}\n"
 "function cueCheck(){const c=$('moreCue');if(!c)return;const off=()=>{c.hidden=true;c.style.visibility='';};const kk=cueKey();if(kk!==cueK){cueK=kk;cueGone=false;clearTimeout(cueArm);cueArm=null;}if(cueGone||tourI>=0||sheetOpen()||askOpen()||window.scrollY>24)return off();")
CUE_OLD2 = "if(!hit.some(q=>q.bottom>y0-M&&q.top<y+M&&q.right>r.left-M&&q.left<r.right+M)){c.style.bottom=(innerHeight-y)+'px';c.style.visibility='';return;}}"
CUE_NEW2 = "if(!hit.some(q=>q.bottom>y0-M&&q.top<y+M&&q.right>r.left-M&&q.left<r.right+M)){c.style.bottom=(innerHeight-y)+'px';c.style.visibility='';if(!cueArm)cueArm=setTimeout(()=>{if(cueKey()!==cueK)return;cueGone=true;const g=$('moreCue');if(g){g.hidden=true;g.style.visibility='';}},6500);return;}}"

# ---------- frase de las horas (una sola clave por número; la cifra va en un <span> para poder ser más grande) ----------
HRS_FN = ("/* Hoy · las horas que faltan, en una sola frase (cambia la clave si es 1): no se arma con pedazos. La cifra va en un <span> (la hace más grande el CSS de cada maqueta) y conserva el carrete. */\n"
 "const hrsFrase=th=>{const n=Math.round(th);return t(n===1?'hrs_left_1':'hrs_left',{hours:`<span class=\"hh-n\"><span data-roll=\"${n}\">${hrs(th)}</span></span>`});};\n")

# ---------- la cajita de las tres (la de F1) ----------
CAJA_CSS_F1 = None  # se saca de F1 abajo
CAJA_JS = ("/* ===== F1-CAJITA:inicio · la cajita de las tres maquetas (F1 la dibujó; F2 y F3 la usan tal cual): un solo botón con rótulo, número, bajada y «›»; sin puerta de texto. Solo dibuja ===== */\n"
 "const f1mini=(id,act,eb,num,sub)=>{const T=act?'button':'div';return `<${T} class=\"f1-mini\" id=\"${id}\"${act?` data-action=\"${act}\"`:''}><span class=\"e\">${eb}</span><span class=\"f1-nw\"><span class=\"num\">${num}</span></span><span class=\"sub\"><span>${sub||''}</span>${act?'<span class=\"chev\" aria-hidden=\"true\">›</span>':''}</span></${T}>`;};\n"
 "/* las dos cajitas de Hoy, iguales en F1, F2 y F3: «Hasta que te paguen» (con «hasta el 24», que no se parte) y «Debés en total» (en colones) */\n"
 "const f1cajas=free=>{const fn=Math.max(money(Math.abs(free)).length,money(totalDebt()).length),hasD=totalDebt()>.005,\n"
 "  until=!(S.essentials>0)?f1mini('untilCard','ess',t('eb_until'),'',t('until_need_ess')):f1mini('untilCard','until',free>=0?t('eb_until'):t('mn_short'),money(Math.abs(free)),free>=0?`<span class=\"nw\">${t('until_to',{payday:ordDay(paydays().next.getDate())})}</span>`:'');\n"
 "  return `<div class=\"f1-duo\" style=\"--n:${fn}\">${until}${f1mini('owedCard',hasD?'total':'',t('eb_total'),money(totalDebt()),S.debts.length>1?t('debts_hero',{count:S.debts.length}):'')}</div>`;};\n"
 "/* ===== F1-CAJITA:fin ===== */\n")

def cue_edits(e):
    e.rep(CUE_OLD1, CUE_NEW1, 'cue-1'); e.rep(CUE_OLD2, CUE_NEW2, 'cue-2')

# =====================================================================
# F1
# =====================================================================
def f1():
    e = Ed('F1')
    cue_edits(e)
    # I18N: fuera f1_faltan y f1_horas; entran las dos de la frase
    e.rep('f1_faltan:"Te faltan", f1_horas:"horas de trabajo para salir", f1_week:"Por semana",', I18N_ES + 'f1_week:"Por semana",', 'i18n-es')
    e.rep('f1_faltan:"You still need", f1_horas:"work hours to get out of debt", f1_week:"Per week",', I18N_EN + 'f1_week:"Per week",', 'i18n-en')
    # CSS: marcas alrededor de la cajita + «hasta el 24» sin partirse
    e.rep('.f1-duo{display:grid;', '/* --- F1-CAJITA:inicio · la cajita de las tres maquetas (F2 y F3 la copian tal cual) --- */\n.f1-duo{display:grid;', 'css-caja-ini')
    e.rep('.f1-mini .sub .chev{flex:none;font-size:1.25rem;line-height:1}\n', '.f1-mini .sub .nw{white-space:nowrap} /* «hasta el 24» no se parte en dos renglones */\n.f1-mini .sub .chev{flex:none;font-size:1.25rem;line-height:1}\n/* --- F1-CAJITA:fin --- */\n', 'css-caja-fin')
    # CSS: la frase de las horas (reemplaza .f1n / .f1b / .f1u de la cabecera de horas; .f1h/.f1n/.f1b/.f1u se siguen usando en «Debés en total» de Deudas)
    e.rep('.f1s{display:block;margin-top:2px}\n', '.f1s{display:block;margin-top:2px}\n'
          '.f1p{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:10px;font-size:var(--t-rotulo);line-height:1.3;color:var(--muted)} /* la frase de las horas: «Te faltan» y la cifra en una fila; lo demás baja si no cabe */\n'
          '.f1p .hh-n{height:1.15em;font:700 2.75rem/1.15 var(--ui);letter-spacing:-.04em;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--text)}\n', 'css-f1p')
    # pantallas bajas: la cifra de 36 px también en la frase; la fecha de Hoy solo se esconde con menos de 700 px de alto (nada más se esconde por la altura)
    e.rep('.f1h{margin-top:8px;padding-bottom:8px}.f1b{font-size:2.25rem}', '.f1h{margin-top:8px;padding-bottom:8px}.f1b,.f1p .hh-n{font-size:2.25rem}', 'css-baja-1')
    e.rep('@media (max-height:600px){.f1 .lead{display:none}}', '@media (max-height:699.98px){.f1-hoy .lead{display:none}} /* misma regla en las tres: con menos de 700 px de alto se esconde la fecha de Hoy; nada más se esconde por la altura */', 'css-baja-2')
    # JS: cajita y cajas con marcas, la cabecera de horas con la frase
    e.rep("const f1mini=(id,act,eb,num,sub)=>{const T=act?'button':'div';return `<${T} class=\"f1-mini\" id=\"${id}\"${act?` data-action=\"${act}\"`:''}><span class=\"e\">${eb}</span><span class=\"f1-nw\"><span class=\"num\">${num}</span></span><span class=\"sub\"><span>${sub||''}</span>${act?'<span class=\"chev\" aria-hidden=\"true\">›</span>':''}</span></${T}>`;};\n",
          CAJA_JS + HRS_FN +
          "const f1hours=(id,act,phrase)=>{const T=act?'button':'div';return `<${T} class=\"f1h\" id=\"${id}\"${act?` data-action=\"${act}\"`:''}><span class=\"f1p\">${phrase}</span>${act?'<span class=\"chev\" aria-hidden=\"true\">›</span>':''}</${T}>`;};\n", 'js-caja')
    e.rep("  const lt=hrs(th);\n  const hasD=td+cuoT>.005,fn=Math.max(money(Math.abs(free)).length,money(totalDebt()).length),\n"
          "    until=!(S.essentials>0)?f1mini('untilCard','ess',t('eb_until'),'',t('until_need_ess')):f1mini('untilCard','until',free>=0?t('eb_until'):t('mn_short'),money(Math.abs(free)),free>=0?t('until_to',{payday:ordDay(paydays().next.getDate())}):'');\n",
          "  const hasD=td+cuoT>.005;\n", 'js-hoy-1')
    e.rep("${f1head('hoursCard',hasD?'total':'',t('f1_faltan'),`<span data-roll=\"${Math.round(th)}\">${lt}</span>`,t('f1_horas'))}${focus}\n"
          "  <div class=\"f1-duo\" style=\"--n:${fn}\">${until}${f1mini('owedCard',hasD?'total':'',t('eb_total'),money(totalDebt()),S.debts.length>1?t('debts_hero',{count:S.debts.length}):'')}</div>\n",
          "${f1hours('hoursCard',hasD?'total':'',hrsFrase(th))}${focus}\n  ${f1cajas(free)}\n", 'js-hoy-2')
    e.save()

# =====================================================================
# F2 y F3 comparten la cajita y la frase
# =====================================================================
F1TXT = open(f'{SP}/bak-igualar/F1-index.html', encoding='utf-8').read()
def caja_css():
    return grab(open(f'{SP}/maq-F1/app/index.html', encoding='utf-8').read(), '/* --- F1-CAJITA:inicio', '/* --- F1-CAJITA:fin --- */') + '\n'

def f2():
    e = Ed('F2')
    cue_edits(e)
    # I18N
    e.rep('f2_falta:"Te faltan", f2_salir:"horas de trabajo para salir", ', I18N_ES, 'i18n-es')
    e.rep('f2_falta:"You have", f2_salir:"hours of work to get out of debt", ', I18N_EN, 'i18n-en')
    # CSS: la frase de las horas (el mismo bloque, ahora un solo párrafo con la cifra en un span)
    e.rep('.f2-hours .eyebrow{margin:0}\n.f2-hours .num{font-weight:700;font-family:var(--ui);font-size:2.75rem;line-height:1.1;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:2px 0 0;color:var(--text)}\n.f2-hours .sub{font-size:var(--t-lectura);line-height:1.4;color:var(--muted);margin:2px 0 0}\n',
          '.f2-hours .hh{margin:0;font-size:var(--t-lectura);line-height:1.4;color:var(--muted)} /* una sola frase: «Te faltan» / la cifra / «horas de trabajo para salir»; la cifra es un span en bloque */\n'
          '.f2-hours .hh-n{display:block;font-weight:700;font-family:var(--ui);font-size:2.75rem;line-height:1.1;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:2px 0 0;color:var(--text)}\n', 'css-hours')
    # CSS: la cajita de F1 en lugar de las de E1 (esa regla de F2 ya no se usa)
    e.rep('.e1-duo>.card{padding:14px 16px}.e1-duo .mini .door{margin-top:6px;padding-top:6px} /* cajitas de E1 con 16 px de aire (en E1, 20) para que quepan en 390 × 844 */\n',
          caja_css() + '.f2-pay+.f1-duo{margin:0 0 20px}\n', 'css-caja')
    # pantallas bajas: ya no se esconde la ventanita; solo la fecha de Hoy, con menos de 700 px
    e.rep('@media (max-height:600px){.f2-pay .card-art{display:none}.f2-pay .card-art+.eyebrow{min-height:0}} /* 320 × 568: sin la ventanita, «Ya pagué» queda arriba de las pestañas */\n',
          '@media (max-height:699.98px){.f2-date{display:none}} /* misma regla en las tres: con menos de 700 px de alto se esconde la fecha de Hoy; nada más se esconde por la altura */\n', 'css-baja')
    # JS: ayudantes (antes de vToday, después de bigN)
    e.rep("const bigN=h=>` style=\"--n:${String(h).replace(/<[^>]*>/g,'').replace(/&[a-z#0-9]+;/g,'x').length}\"`;\n",
          "const bigN=h=>` style=\"--n:${String(h).replace(/<[^>]*>/g,'').replace(/&[a-z#0-9]+;/g,'x').length}\"`;\n" + CAJA_JS + HRS_FN, 'js-ayudantes')
    e.rep("const f2hours=`<section class=\"f2-hours\" id=\"hoursCard\"><div class=\"eyebrow\">${t('f2_falta')}</div><div class=\"num\"><span data-roll=\"${Math.round(th)}\">${hrs(th)}</span></div><p class=\"sub\">${t('f2_salir')}</p></section>`;",
          "const f2hours=`<section class=\"f2-hours\" id=\"hoursCard\"><p class=\"hh\">${hrsFrase(th)}</p></section>`;", 'js-hours')
    e.rep("<p class=\"lead\">${t('today_is',{date:fmtDate(today())})}</p>\n  ${nameCard}${f2hours}${focus}\n",
          "<p class=\"lead f2-date\">${t('today_is',{date:fmtDate(today())})}</p>\n  ${nameCard}${f2hours}${focus}\n", 'js-date')
    i = e.t.index('  <div class="e1-duo"><section class="card mini" id="homeCard">')
    j = e.t.index('</section></div>\n  ${live?`<div class="e1-row" id="extraCard">', i)
    assert e.t.count('  <div class="e1-duo"><section class="card mini" id="homeCard">') == 1
    e.t = e.t[:i] + '  ${f1cajas(free)}\n  ' + e.t[j + len('</section></div>\n  '):]; e.n += 1
    e.save()

def f3():
    e = Ed('F3')
    cue_edits(e)
    f2src = open(f'{SP}/bak-igualar/F2-index.html', encoding='utf-8').read()
    sobre_css = grab(f2src, '/* --- F2-SOBRE:inicio', '/* --- F2-SOBRE:fin --- */') + '\n'
    lista_css = grab(f2src, '/* --- F2-LISTA:inicio', '/* --- F2-LISTA:fin --- */') + '\n'
    sobre_js = grab(f2src, '/* ===== F2-SOBRE:inicio', '/* ===== F2-SOBRE:fin ===== */') + '\n'
    lista_js = grab(f2src, '/* ===== F2-LISTA:inicio', '/* ===== F2-LISTA:fin ===== */') + '\n'
    f2case = "    case 'f2list':f2List=!f2List;render(true);{const g=document.getElementById('f2Tog');if(g)g.focus({preventScroll:true});}break; /* F2 · sobres ⇄ lista */\n"
    assert f2case in f2src
    # I18N: fuera f3_list y f3_one; entran los de F2 (sobres, lista), until_to y la frase de las horas
    e.rep('f3_list:"Ver todas en lista",f3_one:"Ver una por una", ',
          I18N_ES + 'f2_due_mo:"toca pagar el {day} · {amount} al mes", f2_list:"Ver todas en lista", f2_one:"Ver de a una", until_to:"hasta el {payday}", ', 'i18n-es')
    e.rep('f3_list:"See all as a list",f3_one:"See one by one", ',
          I18N_EN + 'f2_due_mo:"due on the {day} · {amount} a month", f2_list:"See all as a list", f2_one:"See one at a time", until_to:"until the {payday}", ', 'i18n-en')
    # la frase de las horas dentro de la banda: letra de tinta (--text) y la cifra en un span que se achica con --p
    e.rep(".f3-band .big{display:block;margin:0;font-size:var(--fs);line-height:1.15;letter-spacing:-.045em;transform-origin:0 100%;transform:scale(calc(1 - var(--p)*var(--k)))}\n",
          ".f3-band .big{display:block;margin:0;font-size:var(--fs);line-height:1.15;letter-spacing:-.045em;transform-origin:0 100%;transform:scale(calc(1 - var(--p)*var(--k)))}\n"
          ".f3-band .hh{display:block;font-size:var(--t-rotulo);line-height:1.3;font-weight:600;color:var(--text)} /* la frase de las horas: una sola clave; tinta del texto para que se lea sobre el velo */\n"
          ".f3-band .hh-n{font-family:var(--ui);font-weight:700;font-size:calc(var(--fs)*(1 - var(--p)*var(--k)));line-height:1.1;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap}\n", 'css-hh')
    # contraste (cambio 8): el velo de izquierda a derecha ya no empieza a aclararse en el 30 % sino en el 75 % del ancho, y la caja del texto se angosta con --p hasta ese 75 %: la frase (más larga que el rótulo de antes) queda siempre sobre el velo. Más la letra de tinta (--text) en vez de la azul (--cta).
    e.rep(".f3-art:after{background:linear-gradient(to bottom,transparent 14%,var(--hero) 58%);background:linear-gradient(to bottom,transparent 14%,color-mix(in srgb,var(--hero) 92%,transparent) 58%,color-mix(in srgb,var(--hero) 96%,transparent));opacity:calc(1 - var(--p))}\n"
          ".f3-art:before{background:linear-gradient(to right,var(--hero) 30%,transparent 100%);background:linear-gradient(to right,color-mix(in srgb,var(--hero) 94%,transparent) 30%,color-mix(in srgb,var(--hero) 15%,transparent) 100%);opacity:var(--p)}\n",
          ".f3-art:after{background:linear-gradient(to bottom,transparent 14%,var(--hero) 58%);background:linear-gradient(to bottom,transparent 14%,color-mix(in srgb,var(--hero) 92%,transparent) 58%,color-mix(in srgb,var(--hero) 96%,transparent));opacity:calc(1 - var(--p))}\n"
          ".f3-art:before{background:linear-gradient(to right,var(--hero) 75%,transparent 100%);background:linear-gradient(to right,color-mix(in srgb,var(--hero) 94%,transparent) 75%,color-mix(in srgb,var(--hero) 15%,transparent) 100%);opacity:var(--p)}\n", 'css-velo')
    e.rep(".f3-txt{position:absolute;left:20px;right:48px;bottom:calc(12px - var(--p)*6px);display:block}",
          ".f3-txt{position:absolute;left:20px;right:calc(48px + var(--p)*(25% - 48px));bottom:calc(12px - var(--p)*6px);display:block} /* al encogerse, el texto no pasa del 75 % del ancho (ahí termina el velo sólido) */", 'css-txt')
    # contraste (cambio 8), también en la banda de la mesa (Tu plata): su rótulo «Lo que te queda» era azul (--cta) sobre el mismo velo; pasa a la tinta del texto
    e.rep(".f3-band .eyebrow{display:block;margin:0 0 2px;color:var(--cta);font-weight:600;transform:translateY(calc(var(--p)*var(--k)*var(--fs)*1.15))}",
          ".f3-band .eyebrow{display:block;margin:0 0 2px;color:var(--text);font-weight:600;transform:translateY(calc(var(--p)*var(--k)*var(--fs)*1.15))}", 'css-eyebrow-tinta')
    # Ya pagué: el botón normal (--cta), no albaricoque
    e.rep("/* Hoy: el pago que sigue, compacto: arriba el rótulo, el monto (32 px) y quién; a la derecha «Ya pagué» (albaricoque, como en E3) */",
          "/* Hoy: el pago que sigue, compacto: arriba el rótulo, el monto (32 px) y quién; a la derecha «Ya pagué» (el botón normal, --cta, igual que en todas partes) */", 'css-pay-comment')
    e.rep(".f3-pay .btn{grid-column:2;grid-row:1/3;align-self:center;background:var(--apricot);color:var(--on-apricot);margin:0;white-space:nowrap}",
          ".f3-pay .btn{grid-column:2;grid-row:1/3;align-self:center;margin:0;white-space:nowrap}", 'css-pay-btn')
    # pantallas bajas: solo la fecha de Hoy
    e.rep('@media (max-height:700px){#view[data-tab="today"]>.lead,#view[data-tab="savings"]>.lead,#view[data-tab="debts"]>.lead{display:none}#view[data-tab="today"]>h1,#view[data-tab="savings"]>h1{margin-bottom:10px}}',
          '@media (max-height:699.98px){#view[data-tab="today"]>.lead{display:none}#view[data-tab="today"]>h1{margin-bottom:10px}} /* misma regla en las tres: con menos de 700 px de alto se esconde la fecha de Hoy; nada más se esconde por la altura */', 'css-baja-lead')
    # CSS: la cajita de F1 en lugar de las de E1 (.f3-duo y .mini)
    i0 = e.t.index('/* las dos cajitas de E1 (subgrid: el rótulo, el número y la línea quedan a la misma altura); toda la cajita se toca, con › */')
    j0 = e.t.index('.f3-row{margin:-4px 0 14px}')
    assert e.t.count('/* las dos cajitas de E1 (subgrid') == 1 and j0 > i0
    e.t = e.t[:i0] + caja_css() + '.f3-pay+.f1-duo{margin:0 0 12px}\n' + e.t[j0:]; e.n += 1
    e.rep('@media (max-height:700px){#view[data-tab="today"],#view[data-tab="savings"]{padding-top:6px}#view[data-tab="today"]>h1,#view[data-tab="savings"]>h1{font-size:1.625rem;margin-bottom:8px}.f3-band{margin-bottom:10px}.f3-pay{padding:12px 20px;margin-bottom:10px}.f3-pay .big{font-size:1.75rem}.f3-pay .linea{line-height:1.35}.f3-duo{margin-bottom:10px}.f3-duo>.card{padding:12px 16px}}',
          '@media (max-height:700px){#view[data-tab="today"],#view[data-tab="savings"]{padding-top:6px}#view[data-tab="today"]>h1,#view[data-tab="savings"]>h1{font-size:1.625rem;margin-bottom:8px}.f3-band{margin-bottom:10px}.f3-pay{padding:12px 20px;margin-bottom:10px}.f3-pay .big{font-size:1.75rem}.f3-pay .linea{line-height:1.35}.f3-pay+.f1-duo{margin-bottom:10px}}', 'css-baja-compacta')
    # CSS: Deudas: fuera el carrusel propio; entran los sobres y la lista de F2 + el arte chico de F3
    a = '.e3-deudas{margin:0 0 14px}\n'
    b = '.f3-lbar{display:block;height:2px;border-radius:2px;background:var(--hair);overflow:hidden;margin:6px 0 4px;width:100%;max-width:160px}.f3-lbar i{display:block;height:100%;background:var(--cta)}\n'
    arte_css = ('/* --- F3-ARTE:inicio · el arte chico de cada deuda (el que F3 ya tenía) dentro del sobre de F2 --- */\n'
      '.f3-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}\n'
      '.f3-top .f2-n{flex:1;min-width:0}\n'
      '.f3-ico{flex:none;width:52px;margin:-8px -2px -8px 0}.f3-ico img,.f3-ico svg{display:block;width:100%;height:auto}\n'
      '/* --- F3-ARTE:fin --- */\n')
    e.between(a, b, sobre_css + lista_css + arte_css, 'css-deudas')
    e.rep('@media (max-height:700px){#view[data-tab="debts"]{padding-top:6px}#view[data-tab="debts"]>h1{font-size:1.625rem;margin-bottom:8px}.f3-total{margin-bottom:10px}.dcar-card{padding:16px 18px 14px}.dcar-bar{margin:8px 0 10px}}',
          '@media (max-height:700px){#view[data-tab="debts"]{padding-top:6px}#view[data-tab="debts"]>h1{font-size:1.625rem;margin-bottom:8px}.f3-total{margin-bottom:10px}}', 'css-baja-deudas')
    # JS: el oyente de scroll ya no mueve los puntitos de F3 (los de F2 tienen el suyo)
    e.rep("/* F3 (maqueta) · la banda se encoge con el scroll: --p va de 0 (200 px) a 1 (64 px). Un solo oyente, pasivo, con requestAnimationFrame. Con «reducir movimiento» no hace nada (la banda nace chica por CSS). Los puntitos siguen al carrusel de Deudas. */\nlet f3List=false; /* F3 · Deudas: false = sobres, true = lista */\n",
          "/* F3 (maqueta) · la banda se encoge con el scroll: --p va de 0 (200 px) a 1 (64 px). Un solo oyente, pasivo, con requestAnimationFrame. Con «reducir movimiento» no hace nada (la banda nace chica por CSS). Los puntitos del carrusel de Deudas son los de F2 (F2-SOBRE). */\n", 'js-f3list')
    e.rep("  const dots=c=>{const f=c.firstElementChild;if(!f)return;const n=c.children.length,w=f.getBoundingClientRect().width+12,i=Math.min(n-1,Math.round(c.scrollLeft/w));document.querySelectorAll('#dcarDots i').forEach((d,k)=>d.classList.toggle('on',k===i));const l=document.getElementById('dcarN');if(l)l.textContent=t('ach_prog_n',{have:i+1,need:n});};\n"
          "  document.addEventListener('scroll',e=>{const tg=e.target;if(tg&&tg.id==='dcar'){dots(tg);return;}if(!q)q=requestAnimationFrame(par);},{capture:true,passive:true});\n",
          "  document.addEventListener('scroll',e=>{const tg=e.target;if(tg&&tg.id==='f2Car')return;if(!q)q=requestAnimationFrame(par);},{capture:true,passive:true});\n", 'js-oyente')
    # JS: ayudantes (bigN de E1, cajita, frase, sobres y lista de F2, arte chico) antes de vToday
    BIGN = "/* E1 · cuántos caracteres tiene el número grande, para que quepa a 56 px o se achique (CSS: --n) */\nconst bigN=h=>` style=\"--n:${String(h).replace(/<[^>]*>/g,'').replace(/&[a-z#0-9]+;/g,'x').length}\"`;\n"
    assert BIGN in f2src
    arte_js = ("/* ===== F3-ARTE:inicio · arte provisional por tipo de deuda: los tres dibujos que ya existen (tarjeta, recibo, calendario) ===== */\n"
      "const f3Art=d=>d.type==='card'?'cards':d.type==='cuotas'?'calendar':'receipt';\n"
      "/* ===== F3-ARTE:fin ===== */\n")
    sobre_js_f3 = sobre_js
    old_n = '<span class="f2-n">${esc(d.name)}</span>'
    assert sobre_js_f3.count(old_n) == 1
    sobre_js_f3 = sobre_js_f3.replace(old_n, '<span class="f3-top"><span class="f2-n">${esc(d.name)}</span><span class="f3-ico" aria-hidden="true">${art(f3Art(d))}</span></span>')
    e.rep("function vToday(){\n", BIGN + CAJA_JS + HRS_FN + arte_js + sobre_js_f3 + lista_js + "function vToday(){\n", 'js-ayudantes')
    # Hoy: la banda con la frase y las dos cajitas
    e.rep("<span class=\"f3-txt\"><span class=\"eyebrow\">${t('eb_hours')}</span><span class=\"big\"><span data-roll=\"${Math.round(th)}\">${hrsTxt}</span> h</span></span>",
          "<span class=\"f3-txt\"><span class=\"hh\">${hrsFrase(th)}</span></span>", 'js-banda')
    i = e.t.index('  <div class="f3-duo"><section class="card mini card-tap" id="homeCard"')
    j = e.t.index('</section></div>\n  ${live?`<div class="f3-row" id="extraCard">', i)
    assert e.t.count('  <div class="f3-duo"><section class="card mini card-tap" id="homeCard"') == 1
    e.t = e.t[:i] + '  ${f1cajas(free)}\n  ' + e.t[j + len('</section></div>\n  '):]; e.n += 1
    # Deudas: los sobres de F2
    a0 = "  /* F3 (maqueta) · sobres: una por deuda"
    assert e.t.count(a0) == 1 and e.t.count("  const car=`<section class=\"e3-deudas\"") == 1
    i = e.t.index(a0)
    j = e.t.index("</section>`;\n  return `<h1>${t('tab_debts')}</h1>", i)
    e.t = e.t[:i] + e.t[j + len("</section>`;\n"):]; e.n += 1
    e.rep("  ${car}\n  <section class=\"card\" id=\"planCard\">", "  ${f2Deudas()}\n  <section class=\"card\" id=\"planCard\">", 'js-car')
    e.rep("    case 'f3-list':f3List=!f3List;render(true);break;\n", f2case, 'js-click')
    e.save()

if __name__ == '__main__':
    which = sys.argv[1:] or ['F1', 'F2', 'F3']
    for m in which: {'F1': f1, 'F2': f2, 'F3': f3}[m]()
