# La maqueta Q: PF (8fb70f06) + la hoja A (merge_a.py) + lo que eligió Wilmer (brief Q, §2). Edición exacta: cada texto a reemplazar aparece UNA vez.
# Entra Q-paso1.html (salida de merge_a.py) y sale maq-Q/index.sinwebp.html. No lee ni imprime la línea const WEBP= (la copia ya no la trae).
# Uso: python3 ed_q.py <SP/q>
import os, sys, hashlib
Q = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(f'{Q}/Q-paso1.html', encoding='utf-8').read()
assert hashlib.md5(s.encode()).hexdigest().startswith('f91c21bd')
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# 1 · PFV fijo en lo que eligió Wilmer; sin «?pf=». «?q=fila» (y maqQuinFila) muestra la quincena como fila (PF4 B tal cual), para comparar con las cajitas (PF3 A)
rep("let PFV={e:'p',c:'p',w:'p',q:'p',t:'p',y:'p'};\n(function(){try{const m=/[?&]pf=([^&#]*)/.exec(location.search);if(m)decodeURIComponent(m[1]).split(',').forEach(x=>{const p=x.split('-');if(p.length===2&&(p[0] in PFV)&&p[1])PFV[p[0]]=p[1];});}catch(e){}})();",
    "let PFV={e:'c',c:'a',w:'1',q:'a',t:'b',y:'si'}; /* Q · lo que eligió Wilmer (PF1 C, PF2c A, PF2a A, PF2b A, PF3 A, PF4 B, PF6): fijo, ya no hay «?pf=» ni selector; el objeto queda para las medidas */\n"
    "/* Q · pf4b B: el consejo de Tu plata (moneyTip) va siempre al final de Hoy (vToday); si acabás de pagar sale la tarjeta de la taza, con el mismo consejo del día */\n"
    "let PFQF=false;(function(){try{PFQF=/[?&]q=fila(&|#|$)/.test(location.search);}catch(e){}})(); /* Q · «?q=fila»: la quincena como fila dentro de «Tu mes» (PF4 B tal cual), para comparar con las dos cajitas (PF3 A) */\n"
    "window.maqQuinFila=function(on){PFQF=on===undefined?!PFQF:!!on;try{render(true);}catch(e){}return PFQF;}; /* el botón «Quincena como fila» del panel */")

# 2 · PF3 A dentro de «Tu mes» (donde PF4 B ponía la fila); tocar cualquiera abre el mismo detalle (pf-q → shPfQuin)
rep("function pfQuinA(){const R=ppQuin();if(!R)return '';const mv=pfMove(R);return `<section class=\"pf-qa\" id=\"pfQuin\">",
    "function pfQuinA(en){const R=ppQuin();if(!R)return '';const mv=pfMove(R),tg=en?'div':'section';return `<${tg} class=\"pf-qa${en?' pf-qm':''}\" id=\"pfQuin\">")
rep("${mv?`<p class=\"body pf-mv\">${mv}</p>`:''}</section>`;}\nfunction pfQuinC",
    "${mv?`<p class=\"body pf-mv\">${mv}</p>`:''}</${tg}>`;}\nfunction pfQuinC")
rep("rows.push(pfQRow());}else if(PFV.q==='b'&&T==='p')rows.push(pfQRow());",
    "rows.push(PFQF?pfQRow():pfQuinA(1));}else if(PFV.q==='b'&&T==='p')rows.push(pfQRow()); /* Q · dos cajitas (PF3 A) en lugar de la fila; con «?q=fila» la fila de PF4 B */")

# 3 · pf4b B: el consejo, siempre, al final de Hoy, arriba de «¿Cómo funciona esta pantalla?». Después de «Ya pagué» queda la tarjeta con la taza de siempre (es el mismo consejo del día: no se repite)
rep("(tipOfDay())}</section>`:''}\n  ${tourRow('today')}", "(tipOfDay())}</section>`:moneyTip()}\n  ${tourRow('today')}")  # (un comentario de JS dentro de la plantilla se ve en pantalla: el comentario va en el bloque de PF)

# 4 · pf1b A (cambiado 13 oct, 8:43 p. m. CR, Wilmer: «Si intenta la opción 1»; el sello de imagen salió como etiqueta de oferta; y 14 oct, 08:02 UTC, Wilmer eligió «D contorno»: el albaricoque con letra oscura sobre fondo oscuro se parece al logo de otra marca): el sello «PRO» es una etiqueta hecha en código, sin imagen: SIN relleno (toma el fondo de la tarjeta o de la hoja), letra --accent y un aro de 2 px --accent por dentro; 44 × 44 en la fila de Tu plata y 72 × 72 arriba de la hoja del PRO. UN solo lugar: pfSeal. Q4 (Wil, 13 oct, 10:44 a. m., «A»): con la etiqueta a la izquierda, el «PRO» de la derecha sobra: sin el PRO la fila ya no lleva valor; con el PRO sigue «Activo». Q8 A (Wil, 14 oct, 07:57 UTC): con el PRO prendido la fila «Presupuesto PRO · Activo» NO lleva etiqueta (la hoja sí); sin el PRO la etiqueta es lo único que dice «PRO» en la fila
rep("function pfPlataEntry(){return (PFV.e==='a'||PFV.e==='c')&&pfShown()?`<div class=\"doors pf-entry\">${door('pf-pro',ppOn()?t('pp_off_t'):t('pf_row'),'','',ppOn()?t('pf_active'):t('pf_tag'))}</div>`:'';}",
    "/* Q · pf1b A · EL SELLO «PRO» ES UNA ETIQUETA HECHA EN CÓDIGO (Wilmer, 13 oct, 8:43 p. m. CR: «Si intenta la opción 1»; el sello de imagen salió como etiqueta de oferta y se descartó). Sin imagen. 44 × 44 en la fila de Tu plata (solo SIN el PRO: con el PRO prendido la fila no lleva etiqueta, Q8 A, 14 oct) y 72 × 72 arriba de la hoja del PRO.\n"
    "   ESTE ES EL ÚNICO LUGAR donde se dibuja. CONTORNO (Wilmer, 14 oct, 08:02 UTC, «D contorno»): sin relleno, letra y aro de 2 px en --accent (token que ya existe; azul de día y celeste de noche), la letra es t('pf_tag'). Va aria-hidden solo la de la hoja (el título de al lado ya dice «PRO»); la de la fila, que solo sale sin el PRO, es lo único que dice «PRO» y el lector de pantalla la lee. Sin dorado, sin <img> */\n"
    "function pfSeal(px){return px===44?`<span class=\"pf-seal pf-seal-44\">${t('pf_tag')}</span>`:`<div class=\"pf-seal pf-seal-72\" aria-hidden=\"true\">${t('pf_tag')}</div>`;}\n"
    "function pfPlataEntry(){if(!((PFV.e==='a'||PFV.e==='c')&&pfShown()))return '';const b=door('pf-pro',ppOn()?t('pp_off_t'):t('pf_row'),'','',ppOn()?t('pf_active'):'');return `<div class=\"doors pf-entry\">${ppOn()?b:b.replace('<span class=\"dl\">',pfSeal(44)+'<span class=\"dl\">')}</div>`;}")   # Q8 A: con el PRO prendido la fila no trae etiqueta; sin el PRO sí
rep("function shPro(){const on=ppOn();openSheet(`<h3>${t('pp_off_t')}</h3>", "function shPro(){const on=ppOn();openSheet(`${pfSeal(72)}<h3>${t('pp_off_t')}</h3>")

# 5 · pf2c-b A: cada gasto guarda de dónde vino (no se muestra): 'pegado' al pegar, 'ejemplo' en el ejemplo del PRO
rep("x={id:uid(),d:localISO(),a:r.a,g:pfGB(k),k,m:r.m}", "x={id:uid(),d:localISO(),a:r.a,g:pfGB(k),k,m:r.m,src:'pegado'}")
rep("{id:uid(),d:iso(4),a:35000,g:'b',m:'SUPER EL EJEMPLO',k:'com'}", "{id:uid(),d:iso(4),a:35000,g:'b',m:'SUPER EL EJEMPLO',k:'com',src:'ejemplo'}")
rep("{id:uid(),d:iso(2),a:8000,g:'q',m:'SODA LA PRUEBA',k:'gus'}", "{id:uid(),d:iso(2),a:8000,g:'q',m:'SODA LA PRUEBA',k:'gus',src:'ejemplo'}")
rep("{id:uid(),d:iso(0),a:12000,g:'q',m:'TIENDA INVENTADA',k:''}", "{id:uid(),d:iso(0),a:12000,g:'q',m:'TIENDA INVENTADA',k:'',src:'ejemplo'}")

# 6 · PF6 + nota: la frase «Este pago no alcanza…» a la vista (fuera de «Cambiar intereses o fecha»), debajo de las cajitas, solo cuando el pago no alcanza
rep("<div class=\"e1-duo\">${mini('ypB',t('dh_principal'))}${mini('ypH',t('dh_hours'))}</div><details",
    "<div class=\"e1-duo\">${mini('ypB',t('dh_principal'))}${mini('ypH',t('dh_hours'))}</div>${y6?'<p class=\"hint yp-live yp-over\" id=\"pOver\" aria-live=\"polite\"></p>':''}<details")
rep("const R6=y6?payInt(d,tot,ins,okDate(($('pDate')||{}).value||today).slice(0,7)):null;if($('pHint'))$('pHint').innerHTML=bad?'':R6&&R6.key?payIntText(d,R6)",
    "const R6=y6?payInt(d,tot,ins,okDate(($('pDate')||{}).value||today).slice(0,7)):null,ov=!bad&&!!R6&&R6.key==='pay_int_over';if($('pOver'))$('pOver').innerHTML=ov?payIntText(d,R6):''; /* Q · PF6: «Este pago no alcanza…» a la vista, solo cuando no alcanza */if($('pHint'))$('pHint').innerHTML=bad||ov?'':R6&&R6.key?payIntText(d,R6)")

# 7 · «los números siempre con comas»: el monto, los intereses y la póliza de «Ya pagué» y la primera quincena del PRO se ven con coma de miles al abrir.
#     Al escribir, el campo no pone comas todavía (pide portar las reglas M de la v7.60: grande, queda pendiente, NOTAS)
rep("const plainIn=x=>", "const pfG=x=>x==null||x===''||!isFinite(+x)?'':Number(x).toLocaleString('en-US',{useGrouping:true,maximumFractionDigits:2}); /* Q · solo para lo que se ve al abrir; num() lee «100,000» como 100000 */\nconst plainIn=x=>")
rep("${field('pInt',t('f_interest'),PI0.field)}${field('pIns',t('f_ins'),d.ins||0)}", "${field('pInt',t('f_interest'),y6?pfG(PI0.field):PI0.field)}${field('pIns',t('f_ins'),y6?pfG(d.ins||0):d.ins||0)}")
rep("field('pInt',t('f_interest'),PI0.field),\n", "field('pInt',t('f_interest'),y6?pfG(PI0.field):PI0.field),\n")
rep("<input id=\"pTotal\" inputmode=\"decimal\" value=\"${esc(plainIn(amount))}\">", "<input id=\"pTotal\" inputmode=\"decimal\" value=\"${esc(y6?pfG(amount):plainIn(amount))}\">")
rep("$('pInt').value=$('pInt').defaultValue=plainIn(r.field)", "$('pInt').value=$('pInt').defaultValue=pfG(r.field)")
rep("${field('pQa',t('pp_q_first'),a||'')}", "${field('pQa',t('pp_q_first'),a?pfG(a):'')}")

# 8 · Choque que el merge no ve: la hoja A reemplaza la hoja vieja del ingreso, y la P había puesto en ella «¿Cada cuánto te pagan?» (quincena del PRO). Se pasa a la hoja A (solo al «Cambiar», solo con el PRO)
rep("<div><label for=\"sEsc\">${t('px_esc_l')}</label>${ingEscIn()}</div><div class=\"btnrow\"><button class=\"btn wide\" data-action=\"ing-save\"",
    "<div><label for=\"sEsc\">${t('px_esc_l')}</label>${ingEscIn()}</div>${ppOn()?ppQField():''}<div class=\"btnrow\"><button class=\"btn wide\" data-action=\"ing-save\"")
rep("function ingDirty(){return ['sSal','sPay','sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue));}",
    "function ingDirty(){return ['sSal','sPay','sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue))||(ppOn()&&ppQDirty());}")
rep("function ingSave(){if(edited('sPay'))", "function ingSave(){if(ppOn()&&!ppQOk())return; /* Q · la quincena del PRO (9b), como en setSave('sal') */if(edited('sPay'))")
rep("S.escolar=Math.max(0,num('sEsc'))||0;\n  save();ingEdit=false;shIng();render(true);}", "S.escolar=Math.max(0,num('sEsc'))||0;if(ppOn())ppQSave();\n  save();ingEdit=false;shIng();render(true);}")

# 9 · textos: ninguno nuevo (la etiqueta usa pf_tag, «PRO» en los dos idiomas); la clave pf_seal_alt de la caja punteada ya no existe

# 9b · dis-q-consejo A (Wil, 13 oct, 10:42 a. m., kanban): el consejo «¿Sabías que…?» sale de Tu plata también sin el PRO (queda solo al final de Hoy); «La O, tal cual» (sin clase en <body>) no cambia
rep("function pfNoTip(){return pfT()!=='p';}",
    "function pfNoTip(){return pfShown();} /* Q · dis-q-consejo A (13 oct): con el PRO o con su puerta (pp-door) el consejo no sale de Tu plata; sin clase, la O tal cual */")

# 9c · dis-o10-menos-texto A (Wil, 13 oct, 3:26 p. m., kanban): la hoja de «Por día» sin la frase de arriba (las filas con números ya dicen lo mismo). Se quita la línea de la hoja y las dos claves (es y en) que quedarían sin uso.
rep("<p class=\"body\">${t('px_day_sheet')}</p><div class=\"px-calc\">", "<div class=\"px-calc\">")
rep(" px_day_sheet:\"Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.\",", "")
rep(" px_day_sheet:\"What you have left this month, split evenly over the days from one payday to the next.\",", "")

# 10 · CSS (solo tokens que ya existen; :root no cambia)
rep("#view .pf-entry .door{padding-right:23px} /* LENGUAJE 11: fuera de una tarjeta, la flechita termina en 347 (a 390) */",
    "#view .pf-entry .door{padding-right:23px} /* LENGUAJE 11: fuera de una tarjeta, la flechita termina en 347 (a 390) */\n"
    "/* Q · etiqueta «PRO» hecha en código (pf1b A, 13 oct; contorno, 14 oct): SIN relleno (toma el fondo de la tarjeta o de la hoja), letra --accent y un aro de 2 px --accent por dentro, rectángulo redondeado; 44 × 44 a la izquierda de la fila de Tu plata (solo sin el PRO) y 72 × 72, centrada, arriba de la hoja del PRO. Solo tokens que ya existen */\n"
    ".pf-seal{flex:none;box-sizing:border-box;display:grid;place-items:center;background:transparent;color:var(--accent);box-shadow:inset 0 0 0 2px var(--accent);border-radius:12px;font-weight:800;letter-spacing:.02em;line-height:1;text-align:center;overflow:hidden}\n"
    ".pf-seal-44{width:44px;height:44px;font-size:.9375rem}\n"
    ".pf-seal-72{width:72px;height:72px;margin:0 auto 10px;border-radius:18px;font-size:1.5rem}\n"
    ".pf-qm{margin:12px 0 0}.pf-qm .pf-qeb{margin-top:0}\n"
    "/* las dos cajitas dentro de la tarjeta «Tu mes»: como las del ahorro dentro de su tarjeta (.px-fduo), con fondo y borde para que se vean */\n"
    "#view[data-tab=\"savings\"] .pf-qm .e1-duo>.card{border-color:var(--hair);background:var(--ink);padding:12px 8px 12px 10px}.pf-qm .e1-duo>.card .chev{top:10px;right:8px}.pf-qm .mini .eyebrow{padding-right:14px}\n"
    "#sheet .yp-over{margin:12px 0 0}#sheet .yp-over:empty{display:none}\n"
    "/* revisor (13 oct), hallazgo 8: los dos botones de la hoja del PRO miden lo mismo aunque uno pase a dos renglones (a 320 «Apagar el PRO» medía 76 px y «Ahora no» 52) */\n"
    "#sheet .pp-pair{align-items:stretch}")

# 11 · 13 oct, 11:27 p. m. CR (14 oct, 05:27 UTC), Wilmer: el nombre en la bienvenida, no en Hoy. (a) Hoy ya no trae la tarjeta chica del nombre (#nameCard); (b) el paso 1 de la bienvenida usa los textos ORIGINALES (t, no pt: con «menos texto» pt daba «¿Cómo te llamo?» y una ayuda vacía). Las claves px_ob_name_q y px_ob_name_hint quedan en el diccionario (paridad es/en sin tocar)
rep("  /* la tarjeta chica del nombre, una sola vez, cuando no hay nombre (spec 6l A, F2 · D2) */\n"
    "  const nameCard=!S.name&&!S.nameAsked?`<section class=\"card\" id=\"nameCard\"><label for=\"hName\">${t('ob_name_q')}</label><input id=\"hName\" autocomplete=\"given-name\" autocapitalize=\"words\" maxlength=\"30\" enterkeyhint=\"done\"><div class=\"btnrow\"><button class=\"btn small\" data-action=\"name-save\">${t('name_ok')}</button><button class=\"btn soft small\" data-action=\"name-later\">${t('name_later')}</button></div></section>`:'';\n", "")
rep("  ${nameCard}${focus}\n", "  ${focus}\n")
rep("<h1 class=\"onb-q\">${pt('ob_name_q')}</h1><p class=\"lead\">${pt('ob_name_hint')}</p>", "<h1 class=\"onb-q\">${t('ob_name_q')}</h1><p class=\"lead\">${t('ob_name_hint')}</p>")
# 12 · 14 oct, 08:03 UTC, Wilmer: «y para la bienvenida, probemos con escena nueva, 390 a ver que tal». SOLO la Q, SOLO el paso 0 de la bienvenida (onbStep===0): la casa animada (houseArt: casa, mecedora, arbusto, agave) se reemplaza por la ESCENA, una imagen aparte (stk/escena-bienvenida-780.webp, 780 × 582, calidad 82, sin metadatos; se arma con armar_app.py desde imagenes/escena-bienvenida-780.webp) a todo el ancho de la pantalla (margen -20px = el relleno de <main>), alt vacío (decorativa: el texto ya lo dice todo), sin las piezas animadas. La Q no usa la noche: la misma imagen de día en claro y oscuro (prueba; Wilmer lo sabe; la noche sin aprobar está en la maqueta del barrio). Las otras casas (las bienvenidas de prueba bv1/bv2/bv3, el paso del nombre, etc.) quedan iguales; houseArt ya no la llama nadie fuera de ellas. Texto nuevo: ninguno.
rep("<section class=\"onb\" data-dir=\"${onbDir}\"><div class=\"onb-art\">${houseArt()}</div><div class=\"eyebrow\">${t('ob_eyebrow')}</div>",
    "<section class=\"onb\" data-dir=\"${onbDir}\"><div class=\"onb-art onb-escena\"><img src=\"stk/escena-bienvenida-780.webp\" alt=\"\" width=\"780\" height=\"582\" decoding=\"async\"></div><div class=\"eyebrow\">${t('ob_eyebrow')}</div>")
rep(".onb-art img,.onb-art svg{width:100%;height:auto;display:block}\n",
    ".onb-art img,.onb-art svg{width:100%;height:auto;display:block}\n"
    "/* Q · la ESCENA de la bienvenida (14 oct): de borde a borde (el relleno de <main> es de 20 px), proporción de la imagen reservada para que no salte al cargar; margen de abajo como el de la casa */\n"
    ".onb-escena{max-width:none;margin:0 -20px 14px;aspect-ratio:780/582;overflow:hidden}.onb-escena img{height:100%;object-fit:cover}\n")
open(f'{Q}/maq-Q/index.sinwebp.html', 'w', encoding='utf-8').write(s)
print('ok', hashlib.md5(s.encode()).hexdigest()[:8], len(s))
