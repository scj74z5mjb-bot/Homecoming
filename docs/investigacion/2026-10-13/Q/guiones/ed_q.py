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
# 13 · 14 oct, 15:45 UTC (9:45 a. m. CR), Wilmer: «puedes hacer que la maqueta tenga el intro nuevo también?». El «intro nuevo» es la maqueta «Bienvenida con el barrio»
#      (docs/investigacion/2026-10-14/casa-weave/barrio/, pedida a las 08:12 UTC: «el todo el barrio sea el fondo de bienvenida, el texto flotando en la calle y toda la animación pasando»).
#      SOLO la Q y SOLO el paso 0 de la bienvenida: reemplaza la imagen fija del bloque 12 (stk/escena-bienvenida-780.webp, que sale del armado) por la composición del barrio:
#      la escena arriba, de borde a borde, con la regla de alto de la maqueta del barrio tal cual (alto = max(min(480 px, alto de pantalla − 330 px), ancho × 1045/1400); a lo ancho, alto × 1400/1045),
#      la cámara que se desliza de lado a lado (70 s, ida y vuelta), el perro que respira (4,2 s) y, de noche (el tema oscuro de la app), las capas de noche con estrellas (dos grupos que titilan) y brillo de ventanas.
#      Debajo, la calle: un color plano (--calle, el de la fila de abajo de la escena; es el ÚNICO color nuevo, #C7DFF7 de día y #323D5B de noche, como en la maqueta del barrio) donde la escena se funde (máscara 88 %)
#      y el texto de la bienvenida de la Q va encima, centrado en lo que queda de pantalla si cabe y, si no, desde arriba con scroll de la página (sus claves t() de siempre, es y en; los estilos de letra de la Q; sin texto nuevo).
#      Los botones y enlaces de la Q no cambian (Empezar, datos de ejemplo, «Ya uso Homecoming en otro teléfono» cuando hay servidor, tema, idioma); la cabecera de la Q queda arriba, igual (la escena empieza debajo).
#      Capas: archivos aparte en stk/ (barrio-escena-dia.webp, barrio-escena-noche.webp, barrio-perro-dia.png, barrio-perro-noche.png, barrio-estrellas-a.png, barrio-estrellas-b.png, barrio-ventanas-brillo.png; copias en imagenes/; ninguna en base64).
#      Con «reducir movimiento» no corre ninguna animación, no hay entrada (todo visible de una) y la cámara queda centrada. Clases con prefijo bz- (no chocan con nada de la Q).
#      OJO, regla 8 (decide Wilmer): la NOCHE del barrio NO está aprobada (es una prueba), y el brillo de las estrellas y de las ventanas lo pinta el código (el arte solo dice dónde va; color y desenfoque los puso armar_capas.py del barrio). Si no se acepta, se quitan esas dos capas y quedan la cámara y el perro.
# 13b · 14 oct, 16:06 y 16:09 UTC, Wilmer: «con la animación de entrada, algo así es lo que I envision … fluido, sin stutter, textos claros» (referencia: una bienvenida de Figma; solo se toma el movimiento, ninguna pieza).
#      Sin tirones: se animan SOLO transform y opacity (y el blur del título); nada mueve el layout; will-change solo en la cámara. Las capas se decodifican (img.decode) ANTES de mostrar la escena y de arrancar nada; mientras, se ve el color de la calle.
#      Entrada, una sola vez al abrir el paso 0 (y otra vez después de «Borrar todo»), con la curva cubic-bezier(.22,1,.36,1): 0–0,6 s la escena (opacidad 0→1, escala 1,04→1); 0,3–0,9 s el título (opacidad, 10 px→0, blur 6 px→0) y la línea de arriba
#      («TU COMPAÑERO FINANCIERO», mismo tiempo, sin blur: el encargo no la nombra); 0,5–1,1 s la frase, 0,58 s la promesa y 0,66 s la privacidad (sin blur, escalonadas 80 ms); 0,8–1,4 s los botones (16 px→0).
#      Al terminar (1,45 s; los botones terminan a 1,4 s) se quitan las animaciones de la entrada (sin ellas el título quedaba con filter:blur(0px), otra capa) y arrancan la cámara y el perro desde el borde izquierdo, quietos (la curva ease-in-out arranca de cero: sin salto). Los botones se pueden tocar DESDE EL INICIO (también invisibles, mientras entran).
#      Recargar o tocar el tema no repiten la entrada (sessionStorage, con try/catch; si el navegador no lo deja, solo vale en memoria); al tocar el tema la escena es la MISMA (no se rearma): la cámara sigue donde iba y las capas de día y noche se funden (0,8 s).
rep("else if(onbStep===0){v.innerHTML=`<section class=\"onb\" data-dir=\"${onbDir}\"><div class=\"onb-art onb-escena\"><img src=\"stk/escena-bienvenida-780.webp\" alt=\"\" width=\"780\" height=\"582\" decoding=\"async\"></div><div class=\"eyebrow\">${t('ob_eyebrow')}</div>",
    "else if(onbStep===0){bzPon(v,`<section class=\"onb onb-barrio\" data-dir=\"${onbDir}\"><div class=\"bz-escena\" aria-hidden=\"true\"><div class=\"bz-cuadro\"><div class=\"bz-camara\">"
    "<div class=\"bz-capa bz-dia\"><img class=\"bz-fondo\" src=\"stk/barrio-escena-dia.webp\" alt=\"\" width=\"1400\" height=\"1045\"><img class=\"bz-perro\" src=\"stk/barrio-perro-dia.png\" alt=\"\" width=\"136\" height=\"111\"></div>"
    "<div class=\"bz-capa bz-noche\"><img class=\"bz-fondo\" src=\"stk/barrio-escena-noche.webp\" alt=\"\" width=\"1400\" height=\"1045\"><img class=\"bz-perro bz-n\" src=\"stk/barrio-perro-noche.png\" alt=\"\" width=\"141\" height=\"114\">"
    "<img class=\"bz-brillo bz-ventanas\" src=\"stk/barrio-ventanas-brillo.png\" alt=\"\" width=\"1400\" height=\"1045\"><img class=\"bz-brillo bz-estrellas bz-a\" src=\"stk/barrio-estrellas-a.png\" alt=\"\" width=\"1400\" height=\"1045\"><img class=\"bz-brillo bz-estrellas bz-b\" src=\"stk/barrio-estrellas-b.png\" alt=\"\" width=\"1400\" height=\"1045\"></div>"
    "</div></div></div><div class=\"bz-calle\"><div class=\"bz-texto\"><div class=\"eyebrow\">${t('ob_eyebrow')}</div>")
rep("<p class=\"hint onb-priv\">${t('ob_privacy')}</p></section>`;}", "<p class=\"hint onb-priv\">${t('ob_privacy')}</p></div></div></section>`,bzV);}")
# lo que había en pantalla antes de dibujar (para no rearmar la escena al tocar el tema)
rep("headLabels();const v=$('view');\n  /* spec 6l N", "headLabels();const v=$('view'),bzV=v.querySelector('.onb-barrio .bz-escena');\n  /* spec 6l N")
# la clase onb-barrio en <body> (para la calle debajo de todo y <main> sin relleno) solo mientras se ve el paso 0 de la Q; se quita en el resto de la bienvenida, en Armá tu plan, en Ajustes y en las pestañas
rep("document.body.classList.add('onb-mode','onb-first');", "document.body.classList.add('onb-mode','onb-first');document.body.classList.toggle('onb-barrio',onbStep===0&&!bvOpt());")
rep("document.body.classList.remove('onb-mode','onb-first');", "document.body.classList.remove('onb-mode','onb-first','onb-barrio');", 2)
rep("document.body.classList.add('onb-mode');document.body.classList.remove('onb-first');", "document.body.classList.add('onb-mode');document.body.classList.remove('onb-first','onb-barrio');")
# «Borrar todo» vuelve a mostrar la entrada
rep("onbStep=0;onbWarned=false;onbData.debt=", "bzOlvida();onbStep=0;onbWarned=false;onbData.debt=")
rep("function onbNext(){",
    "/* Q · BARRIO (13b) · la entrada de la bienvenida: espera a que las capas estén decodificadas, entra una sola vez (no al recargar ni al tocar el tema; sí después de «Borrar todo») y arranca la cámara al terminar.\n"
    "   bzPon: si la escena ya estaba en pantalla (tocar el tema, cambiar el idioma, otro render a medio entrar), la escena sigue viva (la cámara no salta, las capas se funden y la entrada no se corta); si el texto cambió (el idioma) se cambia solo el texto; si no había escena, se dibuja todo. */\n"
    "let bzYa=false;\n"
    "function bzVisto(){if(bzYa)return true;try{return sessionStorage.getItem(KEY+'.bzVisto')==='1';}catch(e){return false;}}\n"
    "function bzOlvida(){bzYa=false;try{sessionStorage.removeItem(KEY+'.bzVisto');}catch(e){}}\n"
    "function bzPon(v,html,viejo){const s0=viejo&&viejo.parentNode;\n"
    "  if(s0&&s0.isConnected){const tp=document.createElement('template');tp.innerHTML=html;const nc=tp.content.querySelector('.bz-calle'),oc=s0.querySelector('.bz-calle');if(nc&&oc){if(nc.innerHTML!==oc.innerHTML){oc.replaceWith(nc);if(s0.classList.contains('bz-listo'))s0.classList.remove('bz-entra');bzMide();}return;}}\n"
    "  v.innerHTML=html;bzArranca();}\n"
    "/* Q · BARRIO (arreglo del 14 oct, tarde, pedido del coordinador: la bienvenida no puede esconder «Empezar»). La escena toma el alto que sobra: alto de la escena = alto visible − lo que hay arriba\n"
    "   (cabecera y, en la publicable, la barra de la maqueta: se mide dónde empieza la bienvenida) − el alto real del texto (con su relleno); entre 180 y 480 px. Si ni con 180 cabe el texto, la calle hace scroll\n"
    "   por dentro (bz-apretado) y «Empezar» se queda pegado abajo de la caja (position:sticky) hasta que llega a su sitio, arriba de «Ver con datos de ejemplo». La cámara sigue con la proporción del arte\n"
    "   (ancho = alto × 1400/1045 = alto × 1,3397): mide lo que la escena o, si la escena es más baja que el ancho de la pantalla × 1045/1400, ese alto (para cubrir la pantalla de lado a lado), pegada abajo (se recorta el cielo). */\n"
    "let bzOyen=false;\n"
    "function bzMide(){const s=document.querySelector('#view .onb-barrio');if(!s)return;const c=s.querySelector('.bz-calle'),tx=s.querySelector('.bz-texto');if(!c||!tx)return;\n"
    "  const vv=window.visualViewport,H=vv?vv.height:innerHeight,arriba=s.getBoundingClientRect().top+(window.scrollY||0),disp=Math.max(0,H-arriba),cs=getComputedStyle(c),\n"
    "    texto=tx.getBoundingClientRect().height+parseFloat(cs.paddingTop)+parseFloat(cs.paddingBottom),vis=s.clientWidth||innerWidth,E=Math.round(Math.min(480,Math.max(180,disp-texto))),C=Math.max(E,vis*1045/1400);\n"
    "  s.style.flex='none';s.style.setProperty('--bz-disp',disp+'px'); /* flex:none: que <main> (alto mínimo de la pantalla) no la estire más allá de lo visible */s.style.setProperty('--bz-alto',E+'px');s.style.setProperty('--bz-cam',C+'px');s.style.setProperty('--bz-ancho',(C*1400/1045)+'px');s.style.setProperty('--bz-vis',vis+'px');\n"
    "  s.classList.toggle('bz-apretado',disp-E<texto-.5);\n"
    "  if(!bzOyen){bzOyen=true;addEventListener('resize',bzMide);if(window.visualViewport)visualViewport.addEventListener('resize',bzMide);}}\n"
    "function bzArranca(){const s=document.querySelector('#view .onb-barrio');if(!s)return;bzMide();\n"
    "  if(matchMedia('(prefers-reduced-motion:reduce)').matches){bzYa=true;s.classList.add('bz-listo','bz-fin');return;}\n"
    "  const entra=!bzVisto(),ims=[...s.querySelectorAll('.bz-escena img')];if(entra){bzYa=true;s.classList.add('bz-entra');try{sessionStorage.setItem(KEY+'.bzVisto','1');}catch(e){}}\n"
    "  const listo=()=>{if(!s.isConnected||s.classList.contains('bz-listo'))return;s.classList.add('bz-listo');setTimeout(()=>{if(s.isConnected){s.classList.remove('bz-entra');s.classList.add('bz-fin');}},entra?1450:0);};\n"
    "  if(!entra&&ims.every(i=>i.complete&&i.naturalWidth)){listo();return;}\n"
    "  Promise.all(ims.map(i=>i.decode?i.decode().catch(()=>{}):Promise.resolve())).then(listo);setTimeout(listo,4000);}\n"
    "function onbNext(){")
rep("/* Q · la ESCENA de la bienvenida (14 oct): de borde a borde (el relleno de <main> es de 20 px), proporción de la imagen reservada para que no salte al cargar; margen de abajo como el de la casa */\n"
    ".onb-escena{max-width:none;margin:0 -20px 14px;aspect-ratio:780/582;overflow:hidden}.onb-escena img{height:100%;object-fit:cover}\n",
    "/* Q · BARRIO (inicio) · la bienvenida con el barrio (14 oct, 15:45 UTC, Wilmer: «puedes hacer que la maqueta tenga el intro nuevo también?»; composición de la maqueta del barrio; entrada 13b). Color nuevo: SOLO --calle (el de la calle del arte), de noche y de día; lo demás, tokens de la Q.\n"
    "   La noche del barrio NO está aprobada (prueba) y el brillo de estrellas y ventanas lo pinta el código (regla 8: decide Wilmer). Solo se animan transform y opacity (y el blur del título en la entrada). */\n"
    "body.onb-barrio{--calle:#323D5B}\n"
    ":root.light body.onb-barrio,:root[data-theme=\"light\"] body.onb-barrio{--calle:#C7DFF7}\n"
    "body.onb-barrio main{padding:0;background:var(--calle);display:flex;flex-direction:column}\n"
    ".onb.onb-barrio{--bz-h:100vh;--bz-vis:min(100vw,560px);--bz-alto:max(min(480px,calc(var(--bz-h) - 330px)),calc(var(--bz-vis)*1045/1400));--bz-ancho:calc(var(--bz-cam,var(--bz-alto))*1400/1045);flex:1 0 auto;display:flex;flex-direction:column;padding:0;height:var(--bz-disp,auto)}\n"
    "@supports (height:1dvh){.onb.onb-barrio{--bz-h:100dvh}}\n"
    ".bz-escena{position:relative;flex:none;height:var(--bz-alto);overflow:hidden;background:var(--calle)}\n"
    ".bz-cuadro{position:absolute;left:0;top:0;right:0;bottom:0;transform-origin:50% 50%}\n"
    ".bz-camara{position:absolute;left:0;top:calc(var(--bz-alto) - var(--bz-cam,var(--bz-alto)));height:var(--bz-cam,var(--bz-alto));width:var(--bz-ancho);will-change:transform}\n"
    ".bz-fin .bz-camara{animation:bzDeriva 70s ease-in-out infinite alternate}\n"
    "@keyframes bzDeriva{from{transform:translateX(0)}to{transform:translateX(calc(var(--bz-vis) - var(--bz-ancho)))}}\n"
    ".bz-capa{position:absolute;left:0;top:0;right:0;bottom:0;transition:opacity .8s}.bz-capa img{position:absolute;display:block;max-width:none}\n"
    ".bz-fondo{left:0;top:0;width:100%;height:100%;-webkit-mask-image:linear-gradient(#000 88%,transparent);mask-image:linear-gradient(#000 88%,transparent)}\n"
    ".bz-perro{left:44.36%;top:61.24%;width:9.7%;height:auto;transform-origin:50% 100%}.bz-perro.bz-n{left:44.07%;top:61.43%;width:10.04%}\n"
    ".bz-fin .bz-perro{animation:bzRespira 4.2s ease-in-out infinite}\n"
    "@keyframes bzRespira{0%,100%{transform:scale(1,1)}50%{transform:scale(1.004,1.022)}}\n"
    ".bz-brillo{left:0;top:0;width:100%;height:auto;mix-blend-mode:screen;opacity:0}\n"
    ".bz-estrellas.bz-a{animation:bzTitila 5s ease-in-out infinite alternate}.bz-estrellas.bz-b{animation:bzTitila 7.3s ease-in-out -2s infinite alternate}\n"
    "@keyframes bzTitila{from{opacity:.15}to{opacity:.95}}\n"
    ".bz-ventanas{animation:bzCalor 6s ease-in-out infinite alternate}\n"
    "@keyframes bzCalor{from{opacity:.05}to{opacity:.35}}\n"
    ".bz-dia{opacity:0}:root.light .bz-dia,:root[data-theme=\"light\"] .bz-dia{opacity:1}:root.light .bz-noche,:root[data-theme=\"light\"] .bz-noche{opacity:0}\n"
    "/* 13b · la entrada: hasta que las capas estén decodificadas se ve la calle; después entra una vez (bz-entra) y la cámara y el perro arrancan con bz-fin. Los botones se tocan desde el inicio */\n"
    ".onb.onb-barrio:not(.bz-listo) .bz-cuadro,.onb.bz-entra:not(.bz-listo) .bz-texto>*{opacity:0}\n"
    ".onb.onb-barrio.bz-entra{animation:none}\n"
    ".bz-entra.bz-listo .bz-cuadro{animation:bzEntraEsc .6s cubic-bezier(.22,1,.36,1) both}\n"
    ".bz-entra.bz-listo .bz-texto h1{animation:bzEntraTit .6s cubic-bezier(.22,1,.36,1) .3s both}\n"
    ".bz-entra.bz-listo .bz-texto .eyebrow{animation:bzEntraTxt .6s cubic-bezier(.22,1,.36,1) .3s both}\n"
    ".bz-entra.bz-listo .bz-texto .lead{animation:bzEntraTxt .6s cubic-bezier(.22,1,.36,1) .5s both}\n"
    ".bz-entra.bz-listo .bz-texto .onb-promise{animation:bzEntraTxt .6s cubic-bezier(.22,1,.36,1) .58s both}\n"
    ".bz-entra.bz-listo .bz-texto .onb-priv{animation:bzEntraTxt .6s cubic-bezier(.22,1,.36,1) .66s both}\n"
    ".bz-entra.bz-listo .bz-texto button{animation:bzEntraBtn .6s cubic-bezier(.22,1,.36,1) .8s both}\n"
    "@keyframes bzEntraEsc{from{opacity:0;transform:scale(1.04)}to{opacity:1;transform:none}}\n"
    "@keyframes bzEntraTit{from{opacity:0;transform:translateY(10px);filter:blur(6px)}to{opacity:1;transform:none;filter:none}}\n"
    "@keyframes bzEntraTxt{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}\n"
    "@keyframes bzEntraBtn{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}\n"
    "/* el texto, sobre la calle: centrado en lo que queda de pantalla si cabe; si no, desde arriba y la página baja con el dedo. Adentro, el texto de la Q tal cual (mismos márgenes: .bz-texto es un bloque normal) */\n"
    ".bz-calle{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;justify-content:center;padding:6px 20px calc(32px + env(safe-area-inset-bottom,0px))}\n"
    "/* si ni con la escena de 180 px cabe el texto: la calle hace scroll por dentro y «Empezar» queda a la vista, pegado abajo de la caja, hasta que llega a su sitio */\n"
    ".bz-apretado .bz-calle{justify-content:flex-start;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}\n"
    ".bz-apretado .bz-texto [data-action=onb-next]{position:sticky;bottom:12px;z-index:1;box-shadow:0 0 0 12px var(--calle)}\n"
    "/* arreglo del 14 oct (tarde, pedido del coordinador): «Ver con datos de ejemplo» casi no se ve como botón sobre la calle (su relleno contra la calle: 1,08 de día, 1,04 de noche); subrayado, como el enlace de la maqueta del barrio. La letra ya pasaba (5,78 / 6,16) */\n"
    ".onb.onb-barrio [data-action=onb-demo]{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}\n"
    "@media (prefers-reduced-motion:reduce){.bz-camara,.bz-perro,.bz-brillo,.bz-cuadro,.bz-texto>*{animation:none!important}.bz-camara{transform:translateX(calc((var(--bz-vis) - var(--bz-ancho))/2))}.bz-estrellas.bz-a{opacity:.7}.bz-estrellas.bz-b{opacity:.4}.bz-ventanas{opacity:.2}}\n"
    "/* Q · BARRIO (fin) */\n")
# 14 · 14 oct, 18:42 UTC (12:42 p. m. CR), Wilmer, sobre el aviso del pago (a las 17:37 UTC: el aviso de abajo es chico y el pulgar lo tapa): «Me gusta la B, solo no quiero que sea siempre un festejo GIGANTE,
#      si no, como bueno que dicha pagaste, perfecto, sigamos adelante, probemos con esa». B = «Aviso grande arriba». SOLO para los pagos: «Ya pagué» (la tarjeta de Hoy y la fila deslizable de Deudas,
#      las dos llegan a payConfirm) y «Me cayó plata extra» (extraConfirm). Los otros avisos (toast) quedan como están, abajo.
#      La franja: baja desde arriba, debajo del área segura, de borde a borde con 16 px de margen, 72 px de alto como mínimo (crece si el nombre es largo: el texto no se corta), fondo de tarjeta,
#      borde --hair y una sombra suave (hecha de los tokens --text y --ink: sin colores nuevos). Adentro: un ✓ en un círculo --accent que hace «pop» (escala 0,6 → 1,08 → 1, 300 ms), la línea fuerte
#      pay_toast («Pago anotado. {hours} horas a casa.», la de siempre), la línea chica con dos datos: el nombre de la deuda y el monto pagado (money()), separados por « · » (arreglo del 14 oct, tarde,
#      pedido por el coordinador: yv_paid_toast es de los gastos del año, «pagado» decía que la deuda quedó pagada, concordaba mal y dejaba el ✓ doble; van con textContent, que no interpreta HTML: regla 6) y
#      «Deshacer» (clave undo, la corta que ya existe): hace lo mismo que «Deshacer el último pago» de Progreso (data-action undo-pay: pregunta y deshace el último pago).
#      Arriba la línea fuerte; abajo la chica y «Deshacer» a la derecha (así cabe en ~84 px a 390). Entra en 250 ms (translateY + opacidad), se queda 4 s y se va sola subiendo; se cierra tocándola o deslizándola hacia arriba; con el foco adentro (teclado) no se va sola; Escape la cierra.
#      Sin confeti. La tarjeta de Hoy pasa al pago siguiente con el fundido de siempre (transition → render). Sin texto nuevo en el diccionario.
#      role="status" + aria-live="polite" en la franja (se anuncia el texto y que hay «Deshacer»). Con «reducir movimiento» aparece y se va sin moverse (solo opacidad, sin pop).
#      Durante el recorrido espera, como los avisos de abajo (va por toast(), que la guarda en toastLater; si el recorrido empieza con la franja a la vista, vuelve a la cola).
rep('<div class="toast" id="toast" role="status" aria-live="polite"></div>',
    '<div class="toast" id="toast" role="status" aria-live="polite"></div>\n'
    '<div class="paybar" id="paybar" role="status" aria-live="polite"><span class="pb-ok" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"/></svg></span><strong id="pbA"></strong><span id="pbB"></span><button class="pb-undo" id="pbUndo" type="button" data-action="undo-pay"></button></div> <!-- Q · 14 · la franja del pago -->')
rep("let toastLater=[];function toast(m){if(tourI>=0){toastLater.push(m);return;}",
    "/* Q · 14 · la franja del pago, arriba (Wilmer, 14 oct, 18:42 UTC, opción B). payBar la muestra; payBarOff la quita. Se cierra sola a los 4 s (no mientras el foco está adentro), tocándola, deslizándola hacia arriba o con Escape */\n"
    "let pbT=0;\n"
    "function pbArma(e){if(e._ok)return;e._ok=true;let y0=null,dy=0,mov=false;\n"
    " const mv=ev=>{if(y0===null)return;dy=Math.min(0,ev.clientY-y0);if(Math.abs(ev.clientY-y0)>6)mov=true;if(mov){e.style.transition='none';e.style.transform='translateY('+dy+'px)';}};\n"
    " const up=()=>{removeEventListener('pointermove',mv);removeEventListener('pointerup',up);removeEventListener('pointercancel',up);if(y0===null)return;y0=null;e.style.transition='';if(mov&&dy<-28)payBarOff();else{e.style.transform='';pbTimer();}};\n"
    " e.addEventListener('pointerdown',ev=>{y0=ev.clientY;dy=0;mov=false;clearTimeout(pbT);addEventListener('pointermove',mv);addEventListener('pointerup',up);addEventListener('pointercancel',up);});\n"
    " e.addEventListener('click',ev=>{if(mov){mov=false;ev.stopPropagation();ev.preventDefault();return;}payBarOff();},true); /* tocarla la cierra; si se tocó «Deshacer», el clic sigue a su data-action (undo-pay) */\n"
    " e.addEventListener('focusin',()=>clearTimeout(pbT));e.addEventListener('focusout',ev=>{if(!e.contains(ev.relatedTarget)&&e.classList.contains('on'))pbTimer();});\n"
    " e.addEventListener('keydown',ev=>{if(ev.key==='Escape'){ev.stopPropagation();payBarOff();}});}\n"
    "function pbTimer(){clearTimeout(pbT);const e=$('paybar');if(!e||e.contains(document.activeElement))return;pbT=setTimeout(payBarOff,4000);}\n"
    "function payBar(o){const e=$('paybar');if(!e)return;pbArma(e);const a=e.classList.contains('on');e._o=o;e.style.transition='';e.style.transform='';if(a){e.classList.remove('on');void e.offsetWidth;}e.classList.add('on');\n"
    " $('pbA').textContent=t('pay_toast',{hours:o.hours});$('pbB').textContent=String(o.name)+' · '+money(o.amount);$('pbUndo').textContent=t('undo');pbTimer();} /* el texto va después de hacerla visible: así el lector de pantalla lo anuncia */\n"
    "function payBarOff(){const e=$('paybar');clearTimeout(pbT);if(!e)return;if(e.contains(document.activeElement))document.activeElement.blur();e.classList.remove('on');e.style.transition='';e.style.transform='';e._o=null;achFlush();} /* al irse (sola, tocada, deslizada o con Escape), sale el «Logro nuevo» que esperaba, abajo como siempre */\n"
    "function pbOn(){const e=$('paybar');return !!e&&e.classList.contains('on');}\n"
    "let toastLater=[];function toast(m){if(tourI>=0){toastLater.push(m);return;}if(m&&typeof m==='object'){payBar(m);return;} /* Q · 14 · los pagos van a la franja de arriba */")
# los dos pagos (payConfirm y extraConfirm) mandan lo que la franja necesita; las horas, las mismas que el aviso de siempre
rep("rollNext=true;save();closeSheet();setTimeout(()=>{transition(()=>render(true));toast(t('pay_toast',{hours:hrs(ph)}));},260);}", "rollNext=true;save();closeSheet();setTimeout(()=>{transition(()=>render(true));toast({pago:1,name:d.name,hours:hrs(ph),amount:pr,pid});},260);}")   # «Me cayó plata extra»: lo que bajó
rep("toast(t('pay_toast',{hours:hrs(ph)}))", "toast({pago:1,name:d.name,hours:hrs(ph),amount:tot,pid})")   # «Ya pagué»: el total pagado
# si el recorrido empieza con la franja a la vista, vuelve a la cola (como el aviso de abajo)
rep("{const e=$('toast');if(e&&e.classList.contains('on')){toastLater.push(e.textContent);e.classList.remove('on');}}",
    "{const e=$('toast');if(e&&e.classList.contains('on')){toastLater.push(e.textContent);e.classList.remove('on');}}{const p=$('paybar');if(p&&p.classList.contains('on')&&p._o){toastLater.push(p._o);payBarOff();}} /* Q · 14 */")
# CSS, dentro de lo de PF/Q (solo tokens; la comprobación de colores lo cubre)
rep("</style>",
    "/* Q · 14 · la franja del pago, arriba. Solo tokens que ya existen; la sombra se arma con --text (de día) y --ink (de noche) */\n"
    ".paybar{position:fixed;left:16px;right:16px;top:calc(env(safe-area-inset-top,0px) + 8px);max-width:528px;margin:0 auto;z-index:30;display:grid;grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:'ok a a' 'ok b u';column-gap:10px;align-items:center;min-height:72px;padding:10px 10px 8px 12px;"
    "background:var(--card);color:var(--text);border:1px solid var(--hair);border-radius:18px;box-shadow:0 10px 28px -10px color-mix(in srgb,var(--text) 38%,transparent);"
    "opacity:0;visibility:hidden;transform:translateY(calc(-100% - 16px - env(safe-area-inset-top,0px)));transition:transform .25s cubic-bezier(.4,0,1,1),opacity .25s ease-in,visibility 0s .25s;touch-action:none;cursor:pointer;-webkit-tap-highlight-color:transparent}\n"
    ".paybar.on{opacity:1;visibility:visible;transform:none;transition:transform .25s cubic-bezier(.2,.8,.2,1),opacity .25s ease-out,visibility 0s}\n"
    "html:not(.light):not([data-theme=\"light\"]) .paybar{box-shadow:0 12px 28px -8px var(--ink)}\n"
    ".pb-ok{grid-area:ok;width:36px;height:36px;border-radius:50%;background:var(--accent);color:var(--on-cta);display:grid;place-items:center}\n"
    ".paybar.on .pb-ok{animation:pbPop .3s cubic-bezier(.2,.8,.2,1) .08s both}\n"
    "@keyframes pbPop{0%{transform:scale(.6)}60%{transform:scale(1.08)}100%{transform:none}}\n"
    "#pbA,#pbB{min-width:0;overflow-wrap:anywhere}\n"
    "#pbA{grid-area:a;font:650 .9375rem/1.3 var(--ui)}\n"
    "#pbB{grid-area:b;font-size:var(--t-rotulo);line-height:1.3;color:var(--muted)}\n"
    ".pb-undo{grid-area:u;min-height:44px;min-width:44px;padding:0 10px;border:1px solid var(--line);border-radius:12px;background:transparent;color:var(--cta);font:650 var(--t-rotulo)/1 var(--ui);text-align:center}\n"
    "@media (prefers-reduced-motion:reduce){.paybar,.paybar.on{transform:none;transition:opacity .2s,visibility 0s .2s}.paybar.on{transition:opacity .2s,visibility 0s}.paybar.on .pb-ok{animation:none}}\n"
    "</style>")

# 14b · arreglo del 14 oct (tarde, pedido del coordinador): con la franja a la vista no salen dos avisos a la vez. Si el pago trae un logro, «Logro nuevo: …» espera a que la franja se vaya
#      (sola o cerrada) y sale después, abajo como siempre: se usa la misma cola de los logros que ya esperaba a que se cierre la hoja (achLater / achFlush, spec 6l T8 E14), con una condición más (pbOn).
rep("let achLater=[];function achToast(m){if(sheetOpen()||askOpen()){achLater.push(m);return;}toast(m);}",
    "let achLater=[];function achToast(m){if(sheetOpen()||askOpen()||pbOn()){achLater.push(m);return;}toast(m);} /* Q · 14b · también espera a la franja del pago */")
rep("function achFlush(){if(!achLater.length||sheetOpen()||askOpen())return;const L=achLater;achLater=[];L.forEach((m,i)=>setTimeout(function f(){if(sheetOpen()||askOpen()){achLater.push(m);return;}",
    "function achFlush(){if(!achLater.length||sheetOpen()||askOpen()||pbOn())return;const L=achLater;achLater=[];L.forEach((m,i)=>setTimeout(function f(){if(sheetOpen()||askOpen()||pbOn()){achLater.push(m);return;}")
# 15 · Revisión 8 (1, grave; pedido del coordinador, 14 oct, noche): «Deshacer» desde la franja con un logro esperando en la cola (achLater). Antes, después de «Último pago deshecho.» salía
#      «Logro nuevo: …» de un pago que ya no está. Ahora, al confirmar Deshacer, salen de la cola los logros que ya no están en S.earned (achVale), y achFlush lo vuelve a mirar justo antes de
#      mostrar cada uno (por si el «Sí» llega mientras el logro iba en camino: achFlush lo había sacado de la cola 350 ms antes). Sin texto nuevo.
rep("save();render(true);toast(t('undo_done'));});break;}",
    "achLater=achLater.filter(achVale); /* Q · 15 · el logro del pago deshecho ya no sale */save();render(true);toast(t('undo_done'));});break;}")
rep("function achFlush(){",
    "function achVale(m){const ya=new Set(S.earned||[]);return !ACH.some(a=>!ya.has(a.id)&&m===t('ach_new',{name:t('ach_'+a.id)}));} /* Q · 15 · un «Logro nuevo» en la cola vale solo si ese logro sigue ganado (Deshacer lo pudo quitar) */\n"
    "function achFlush(){")
rep("const e=$('toast');if(e&&e.classList.contains('on')){setTimeout(f,400);return;}toast(m);}",
    "if(!achVale(m))return;const e=$('toast');if(e&&e.classList.contains('on')){setTimeout(f,400);return;}toast(m);}")
# 16 · Revisión 8 (2; pedido del coordinador, 14 oct, noche): el texto de la bienvenida ya no espera a las 7 capas (con la red lenta quedaba hasta 4 s sin nada). El texto y los botones entran a su
#      tiempo apenas se arma la pantalla (la línea de arriba y el título a 0,3 s, la frase a 0,5 s, la promesa a 0,58 s, la privacidad a 0,66 s, los botones a 0,8 s; todo termina a 1,4 s); la escena
#      entra con su fundido (0,6 s) cuando sus capas están decodificadas; la cámara y el perro arrancan cuando terminaron las dos cosas (lo más tarde: 1,45 s desde que se armó la pantalla o 0,65 s
#      desde que la escena está lista). Al recargar (sin entrada) el texto se ve de una y, si las capas no estaban, la escena llega con un fundido (bzFunde). Si el idioma cambia a medio entrar,
#      el texto nuevo se ve de una (bz-ya) y la escena sigue su fundido.
rep("if(nc.innerHTML!==oc.innerHTML){oc.replaceWith(nc);if(s0.classList.contains('bz-listo'))s0.classList.remove('bz-entra');bzMide();}",
    "if(nc.innerHTML!==oc.innerHTML){nc.classList.add('bz-ya');oc.replaceWith(nc);bzMide();}")
rep("const entra=!bzVisto(),ims=[...s.querySelectorAll('.bz-escena img')];",
    "const entra=!bzVisto(),ims=[...s.querySelectorAll('.bz-escena img')],t0=performance.now(),pronto=ims.every(i=>i.complete&&i.naturalWidth);")
rep("const listo=()=>{if(!s.isConnected||s.classList.contains('bz-listo'))return;s.classList.add('bz-listo');setTimeout(()=>{if(s.isConnected){s.classList.remove('bz-entra');s.classList.add('bz-fin');}},entra?1450:0);};",
    "const listo=()=>{if(!s.isConnected||s.classList.contains('bz-listo'))return;s.classList.add('bz-listo');if(!entra&&!pronto)s.classList.add('bz-funde');"
    "setTimeout(()=>{if(s.isConnected){s.classList.remove('bz-entra','bz-funde');s.classList.add('bz-fin');}},entra?Math.max(650,1450-(performance.now()-t0)):(pronto?0:650));};")
rep("if(!entra&&ims.every(i=>i.complete&&i.naturalWidth)){listo();return;}", "if(!entra&&pronto){listo();return;}")
rep(".onb.onb-barrio:not(.bz-listo) .bz-cuadro,.onb.bz-entra:not(.bz-listo) .bz-texto>*{opacity:0}\n",
    ".onb.onb-barrio:not(.bz-listo) .bz-cuadro{opacity:0} /* Q · 16 · solo la escena espera a sus capas; el texto no */\n"
    ".bz-funde .bz-cuadro{animation:bzFunde .6s ease-out both}@keyframes bzFunde{from{opacity:0}to{opacity:1}}\n"
    ".bz-calle.bz-ya .bz-texto>*{animation:none!important}\n")
for sel in ('h1{animation:bzEntraTit', '.eyebrow{animation:bzEntraTxt', '.lead{animation:bzEntraTxt', '.onb-promise{animation:bzEntraTxt', '.onb-priv{animation:bzEntraTxt', 'button{animation:bzEntraBtn'):
    rep(".bz-entra.bz-listo .bz-texto " + sel, ".bz-entra .bz-texto " + sel)
rep("@media (prefers-reduced-motion:reduce){.bz-camara,.bz-perro,.bz-brillo,.bz-cuadro,.bz-texto>*{animation:none!important}",
    "@media (prefers-reduced-motion:reduce){.bz-camara,.bz-perro,.bz-brillo,.bz-cuadro,.bz-funde .bz-cuadro,.bz-texto>*{animation:none!important}")
# 17 · Revisión 8 (3; pedido del coordinador, 14 oct, noche; Wilmer pidió «toda la animación pasando»): en pantallas donde la cámara mide casi lo mismo que la pantalla (se puede deslizar
#      menos de 40 px: 375×667, 390×844 con la barra de la publicable, 320×568…) la cámara quedaba quieta. Ahí va un movimiento lento tipo «Ken Burns»: la cámara a escala 1,10 anclada abajo
#      (crece hacia arriba: se recorta cielo, no la calle ni las casas de abajo) y que va de un borde al otro en ese 10 % y vuelve: 20 s de ida y 20 de vuelta (40 s por vuelta, lo más rápido del
#      encargo: 40–60 s), curva suave de seno (cubic-bezier(.37,0,.63,1)), solo transform. Antes de arrancar ya está a escala 1,10 en el borde izquierdo (no salta). Donde hay 40 px o más
#      (390×844 sin barra: 66 px) sigue la deriva de siempre (70 s). Con «reducir movimiento», nada se mueve (la cámara centrada a escala 1, como antes).
rep("  s.classList.toggle('bz-apretado',disp-E<texto-.5);\n",
    "  s.classList.toggle('bz-apretado',disp-E<texto-.5);\n"
    "  const kb=C*1400/1045-vis<40;s.classList.toggle('bz-kb',kb);s.style.setProperty('--bz-kbx',(vis-1.1*C*1400/1045)+'px'); /* Q · 17 · Ken Burns donde no hay para dónde deslizarse */\n")
rep("@keyframes bzDeriva{from{transform:translateX(0)}to{transform:translateX(calc(var(--bz-vis) - var(--bz-ancho)))}}\n",
    "@keyframes bzDeriva{from{transform:translateX(0)}to{transform:translateX(calc(var(--bz-vis) - var(--bz-ancho)))}}\n"
    "/* Q · 17 · Ken Burns: a escala 1,10 anclada abajo (origen abajo a la izquierda: crece hacia arriba y a la derecha), de borde a borde en 20 s y de vuelta */\n"
    "@media (prefers-reduced-motion:no-preference){.bz-kb .bz-camara{transform-origin:0 100%;transform:scale(1.1)}.bz-kb.bz-fin .bz-camara{animation:bzKB 20s cubic-bezier(.37,0,.63,1) infinite alternate}}\n"
    "@keyframes bzKB{from{transform:translateX(0) scale(1.1)}to{transform:translateX(var(--bz-kbx)) scale(1.1)}}\n")
# 18 · Revisión 8 (4; pedido del coordinador, 14 oct, noche): la franja del pago tapaba la hoja que se abría encima (por ejemplo «Ya pagué» otra vez antes de 4 s, a 320 × 568). Ahora, al abrirse
#      cualquier hoja, la franja se cierra (sin deshacer: el pago queda anotado; si traía un logro esperando, sale cuando se cierre la hoja, como siempre).
rep("function openSheet(html,re,fo){", "function openSheet(html,re,fo){if(pbOn())payBarOff(); /* Q · 18 · la franja del pago no tapa la hoja */")
# 19 · Revisión 8 (5; pedido del coordinador, 14 oct, noche): con un nombre largo a 320 px el « · » podía quedar al principio del renglón («Préstamo Popular / · ₡165,000»). Ahora el espacio de
#      antes del «·» no se corta (U+00A0): el «·» queda siempre pegado al nombre. Sin texto nuevo.
rep("$('pbB').textContent=String(o.name)+' · '+money(o.amount);", "$('pbB').textContent=String(o.name)+'\\u00a0· '+money(o.amount);")
# 20 · Revisión 8 (6; pedido del coordinador, 14 oct, noche): en WebKit (Playwright) la Q con el barrio se caía en 1 de cada 3 aperturas, siempre entre 0,9 y 1,15 s (en plena entrada).
#      La sospecha era mix-blend-mode; medido (30 aperturas cada una): con mezcla 10/30 y 9/30, sin mezcla (brillo ya compuesto) 6/30, capas a 1050 px 7/30, sin máscara 9/30, cámara quieta 5/30,
#      sin img.decode 5/30, SIN NINGUNA IMAGEN 3/30; la PF (sin barrio) 0/30. Sin el filter:blur() animado del título: 0/30 con mezcla y 0/30 sin ella. La causa es el blur animado.
#      El título entra igual que el resto del texto (opacidad y 10 px hacia arriba), sin blur. OJO, cambio visual: el «de borroso a nítido» venía de la referencia de Wilmer (13b); decide él.
#      La mezcla (screen) queda como estaba: quitarla no bajó la caída de forma clara y cambiaba el orden del perro y la luz.
rep("@keyframes bzEntraTit{from{opacity:0;transform:translateY(10px);filter:blur(6px)}to{opacity:1;transform:none;filter:none}}\n",
    "@keyframes bzEntraTit{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}} /* Q · 20 · sin blur: el filter animado tumbaba WebKit */\n")
open(f'{Q}/maq-Q/index.sinwebp.html', 'w', encoding='utf-8').write(s)
print('ok', hashlib.md5(s.encode()).hexdigest()[:8], len(s))
