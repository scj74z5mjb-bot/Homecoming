"""Comprueba que lo que dice la politica de privacidad sigue siendo cierto en el codigo.
Uso: python3 -I politica_vs_codigo.py <index.html> <encuesta.html> <raiz del repo>
La raiz del repo da servidor/boveda.mjs y netlify/functions/sync.mjs (respaldo cifrado, politica del 20 nov 2026).
Falla (exit 1) si aparece una salida de red nueva o si cambian las condiciones que la politica describe.
Sin argumentos (desde pruebas/, como las demas de CLAUDE.md): ../app/index.html, ../app/encuesta.html y la raiz de esta copia (spec 6v8.10 punto 5).
Viene de /mnt/project-files/legal/politica_vs_codigo.py (20 nov 07:23Z, hilo de terminos); se agrego lo de correr sin argumentos y,
el 20 nov (constructor, a pedido de la directora), 3d con u y b, 3h: GET y PUT renuevan el plazo de 90 dias, 3i: la pagina de privacidad nombra u y b, y 3j: el interruptor escondido mientras falte el cliente de 2 f y 2 g (Revision R2)."""
import re, sys, os
if len(sys.argv) < 4:
    _raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
    sys.argv[1:] = [os.path.join(_raiz, 'app', 'index.html'), os.path.join(_raiz, 'app', 'encuesta.html'), _raiz]
idx = open(sys.argv[1], encoding='utf-8').read()
idx = '\n'.join(l for l in idx.split('\n') if 'const WEBP=' not in l)
enc = open(sys.argv[2], encoding='utf-8').read()
import os
raiz = sys.argv[3]
bov = open(os.path.join(raiz, 'servidor', 'boveda.mjs'), encoding='utf-8').read()
syn = open(os.path.join(raiz, 'netlify', 'functions', 'sync.mjs'), encoding='utf-8').read()
fallas = []
def chk(cond, msg):
    if not cond: fallas.append(msg)
# 1. Las unicas llamadas de red de la app son al calendario (/api/cal/) y al respaldo (/api/sync)
apis = re.findall(r'(fetch\(|XMLHttpRequest|sendBeacon|new WebSocket|EventSource\(|importScripts\()', idx)
fetch_targets = set(re.findall(r'fetch\(\s*([A-Za-z_]+)', idx))
chk(fetch_targets <= {'CAL_API', 'API'}, f'fetch a destinos nuevos: {fetch_targets}')
chk(not [a for a in apis if a != 'fetch('], f'otras APIs de red: {set(apis)}')
# 2. Ningun dominio externo cargado (fuentes, analitica, anuncios); solo xmlns de SVG, wa.me y el enlace aprobado de la capa 82
urls = set(re.findall(r'https?://([a-zA-Z0-9.-]+)', idx))
kofi = "const KOFI = 'https://ko-fi.com/homecomingcr';"
enlaces_kofi = re.findall(r'https?://ko-fi\.com[^\'"`\s<]*', idx)
chk(urls <= {'www.w3.org', 'wa.me', 'ko-fi.com'} and (not enlaces_kofi or (enlaces_kofi == ['https://ko-fi.com/homecomingcr'] and idx.count(kofi) == 1)),
    f'dominios externos en la app: {urls - {"www.w3.org", "wa.me", "ko-fi.com"}} o Ko-fi fuera de la capa 82')
chk(not re.search(r'document\.cookie\s*=', idx), 'la app escribe cookies')
# 3. Respaldo cifrado (politica aprobada por Wil el 20 nov 2026, 07:21Z). Reemplaza «el respaldo sigue apagado».
# 3a. «menos tu nombre, el idioma y el tema»
m = re.search(r"SH_KEYS=\[([^\]]*)\]", idx)
claves = set(re.findall(r"'([A-Za-z_]+)'", m.group(1))) if m else set()
chk(m is not None, 'no encontre SH_KEYS')
chk(not claves & {'name', 'nombre', 'lang', 'theme', 'tema'}, f'el respaldo sube nombre, idioma o tema: {claves & {"name","nombre","lang","theme","tema"}}')
# 3b. «la copia se cierra con tu clave de rescate» antes de salir: todo PUT a la boveda lleva seal(
puts = re.findall(r"syncReq\('PUT'.*?,K\.tok\)", idx, re.S)
chk(puts, 'no encontre subidas a la boveda')
chk(all('/v/' in x and 'seal(' in x for x in puts), 'una subida a la boveda no va cerrada con seal()')
# 3c. «Borrar todo» NO borra la copia; «Borrar mi copia del servidor» si. Cuando el cliente mande la marca de 8 dias (2 g, despues de la union
#     de la tanda 4) esta comprobacion pide ademas el POST a /v/ en case 'reset' (lo pidio el hilo de terminos).
m = re.search(r"case 'reset':(.*?)case '", idx, re.S)
chk(m is not None and 'DELETE' not in m.group(1), '«Borrar todo» ahora borra la copia del servidor: la politica dice que no')
# 3j. Interruptor escondido (spec 6v8.49 punto 8; Revision 20 nov, R2): la politica ya promete la marca de 8 dias de «Borrar todo» (2 g) y el
#     reintento del DELETE de «Crear una clave nueva» (2 f), y la app todavia no los hace. Mientras falte ese cliente el respaldo sigue escondido.
#     Cuando llegue (despues de la union de la tanda 4), esta comprobacion se cambia por: POST a /v/ en case 'reset' y el reintento del DELETE.
#     En el MISMO commit cambia RESP_APAGADO (grupo 3i, P139): con el respaldo prendido, 3g, 3i y 3k vuelven a pedir el texto con respaldo.
chk('const SW_RESPALDO=window.HC_RESPALDO===true' in idx, 'el respaldo se puede prender y la app todavia no hace lo que promete la politica (2 f y 2 g): el interruptor tiene que seguir escondido')
#     Y ningun archivo de app/ le da valor a HC_RESPALDO (un <script> en el head lo prenderia; la CSP deja scripts en linea; anexo de Revision a aa2e2179).
#     Los comentarios /* */ y // no cuentan.
_app = os.path.dirname(os.path.abspath(sys.argv[1]))
for _r, _ds, _fs in os.walk(_app):
    for _f in _fs:
        if not _f.endswith(('.html', '.js', '.mjs', '.webmanifest')): continue
        _t = '\n'.join(l for l in open(os.path.join(_r, _f), encoding='utf-8', errors='replace').read().split('\n') if 'const WEBP=' not in l)
        _t = re.sub(r'/\*.*?\*/', '', _t, flags=re.S); _t = re.sub(r'(^|[^:])//[^\n]*', r'\1', _t)
        chk(not re.search(r'HC_RESPALDO\s*=(?!=)|\[\s*[\'"]HC_RESPALDO[\'"]\s*\]\s*=(?!=)', _t), f'{os.path.relpath(os.path.join(_r, _f), _app)} le da valor a HC_RESPALDO: el respaldo se prenderia')
m = re.search(r"case 'sync-del':(.*?)case '", idx, re.S)
chk(m is not None and "syncReq('DELETE','/v/'" in m.group(1), '«Borrar mi copia del servidor» ya no borra la boveda')
# 3d. Lo que guarda el servidor: copia cerrada, version, huella de la contrasena e ids de subida (h, ver, ct, iv, ws); el codigo de 10 min (vence);
#     el dia del ultimo uso (u, 90 dias, spec 6v8.49 2 h) y la fecha de borrado tras «Borrar todo» (b, 2 g). «...r.data» reescribe lo que ya estaba.
permitidas = {'h', 'ver', 'ct', 'iv', 'vence', '...conIds(1)', '...conIds(ver)', 'u', 'b', '...r.data'}
for lit in re.findall(r"tienda\.set\(clave,\s*\{([^}]*)\}", bov):
    ks = {(x.split(':')[0]).strip() for x in lit.split(',') if x.strip()}
    chk(ks <= permitidas, f'el servidor guarda campos nuevos: {ks - permitidas}')
m = re.search(r"const conIds = ver => \((.*?)\);", bov)
chk(m is not None and set(re.findall(r"(\w+):", m.group(1))) <= {'ws', 'w', 'ver'}, 'conIds guarda algo mas que ws {w, ver}')
# 3h. «90 dias sin que ningun telefono la use» (Wil 20 nov 08:02:44Z: leer o escribir la boveda renueva el plazo): GET y PUT escriben u = hoy,
#     la limpieza borra con u de hace mas de 90 dias, y «Borrar todo» (b) a los 8 dias
m = re.search(r"\n  if \(req\.method === 'GET'\) \{(.*?)\n  \}", bov, re.S)
chk(m is not None and re.search(r"tienda\.set\(clave, \{ \.\.\.r\.data, u: hoy \}", m.group(1)), 'leer la copia ya no renueva el plazo de 90 dias')
m = re.search(r"\n  if \(req\.method === 'PUT'\) \{(.*?)\n  \}", bov, re.S)
sets = re.findall(r"tienda\.set\(clave, \{([^}]*)\}", m.group(1)) if m else []
chk(len(sets) == 2 and all('u: hoy' in x for x in sets), 'subir la copia ya no renueva el plazo de 90 dias')
chk(re.search(r"DIAS_SIN_USO = 90;", bov) and 'if (r.data.u < limite) { await borrar(k, r)' in bov, 'cambio el plazo de 90 dias o la limpieza no borra lo viejo')
chk(re.search(r"DIAS_BORRAR = 8;", bov) and 'if (r.data.b && r.data.b <= hoy) await borrar(k, r)' in bov and 'const b = dia(ahora + (DIAS_BORRAR + 1) * 864e5);' in bov and 'if (c && c.etag === r.etag) { await tienda.del(k)' in bov, 'cambio el plazo de 8 dias completos de «Borrar todo» (b = hoy + 9 y se borra el dia b; Wil 20 nov, R4)')
# «…salvo que otro telefono tuyo la siga usando» (Wil 20 nov, H8): el GET contesta b cuando esta marcada, para que el otro telefono la suba
m = re.search(r"\n  if \(req\.method === 'GET'\) \{(.*?)\n  \}", bov, re.S)
chk(m is not None and 'r.data.b ? { ver: r.data.ver, ct: r.data.ct, iv: r.data.iv, b: r.data.b }' in m.group(1), 'el GET ya no contesta b: otro telefono no puede salvar la copia marcada (Wil 20 nov, H8)')
chk(os.path.exists(os.path.join(raiz, 'netlify', 'functions', 'sync-limpiar.mjs')), 'falta la limpieza diaria (netlify/functions/sync-limpiar.mjs)')
# 3i. La pagina de privacidad nombra lo que el servidor guarda de mas: el dia del ultimo uso (u; Wil 20 nov 09:36:05Z, tarjeta
#     cmsg_0133ZathTTJuAGqCPyYETvPGJMKL4bzUQFuuA8G8ZtueBB) y la fecha de borrado tras «Borrar todo» (b)
RESP_APAGADO = 'const SW_RESPALDO=window.HC_RESPALDO===true' in idx   # el interruptor sigue escondido (grupo 3): la beta sale sin respaldo (6v8.10 punto 8, P139)
_pp = os.path.join(raiz, 'app', 'privacidad.html')
priv = open(_pp, encoding='utf-8').read() if os.path.exists(_pp) else ''
chk(priv, 'no encontre app/privacidad.html')
if not RESP_APAGADO and 'u: hoy' in bov: chk('el día en que se usó por última vez' in priv, 'el servidor guarda el dia del ultimo uso (u) y la politica no lo dice')
if not RESP_APAGADO and re.search(r"\{ \.\.\.r\.data, b[ ,]", bov): chk('la fecha en que se borra' in priv, 'el servidor guarda la fecha de borrado (b) y la politica no lo dice')
#     y la pagina en ingles dice lo mismo (spec 6v8.51, Wil 21 nov 07:02:25Z; P184 en ingles, 06:59:16Z)
_pe = os.path.join(raiz, 'app', 'privacy.html')
prive = open(_pe, encoding='utf-8').read() if os.path.exists(_pe) else ''
chk(prive, 'no encontre app/privacy.html (la politica en ingles, spec 6v8.51)')
if not RESP_APAGADO and 'u: hoy' in bov: chk('the day it was last used' in prive, 'el servidor guarda el dia del ultimo uso (u) y la politica en ingles no lo dice')
if not RESP_APAGADO and re.search(r"\{ \.\.\.r\.data, b[ ,]", bov): chk('the date it will be deleted' in prive, 'el servidor guarda la fecha de borrado (b) y la politica en ingles no lo dice')
chk(priv.count('<h3>') == prive.count('<h3>') == 6, 'las dos paginas de la politica no tienen los mismos 6 puntos')
# 3e. Estados Unidos: la tienda no elige region (us-east-2 por defecto, segun Netlify)
chk('getStore' in syn and 'region' not in syn, 'la boveda eligio una region: revisar «Estados Unidos» en la politica')
# 3f. «para eso nosotros no guardamos tu IP»: tope solo con rateLimit de Netlify; el codigo no lee la IP
chk('rateLimit' in syn, 'el respaldo perdio el tope de Netlify por IP')
chk(not re.search(r"context\.ip|x-forwarded-for|x-nf-client-connection-ip|client-ip", syn + bov, re.I), 'el respaldo lee la IP: la politica dice que no la guardamos')
# 3g. La hoja «Privacidad y terminos» ya no dice «no tenemos copia» (tabla de la politica, 20 nov)
for k in ('lg_p1', 'lg_p2'):
    for v in re.findall(k + r":\s*'([^']*)'", idx):
        chk(not re.search(r'no tenemos copia|keep no copy', v, re.I), f'{k} todavia dice que no hay copia')
    if not RESP_APAGADO:
        chk(any(re.search(r'respaldo|backup', v, re.I) for v in re.findall(k + r":\s*'([^']*)'", idx)), f'{k} no menciona el respaldo')
    else:   # 6v8.10 punto 8 (P139, Wil 30 nov 18:00:35Z «Sí, quitar esas frases»): con el respaldo apagado la hoja no habla de él
        chk(not any(re.search(r'respaldo|backup', v, re.I) for v in re.findall(k + r":\s*'([^']*)'", idx)), f'{k} habla del respaldo y la beta lo tiene apagado (P139)')
# 3k. 6v8.10 punto 8 (P139): con el respaldo apagado, las dos paginas de la politica no hablan del respaldo automatico
if RESP_APAGADO:
    _sin = lambda h: re.sub(r'<!--.*?-->', '', h, flags=re.S)   # lo que se ve, sin los comentarios
    chk(not re.search(r'respaldo autom|clave de rescate|copia cerrada|Borrar mi copia del servidor|el respaldo y|copia del respaldo', _sin(priv), re.I), 'privacidad.html habla del respaldo automatico y la beta lo tiene apagado (P139)')
    chk(not re.search(r'automatic backup|rescue key|locked copy|backup copy|Delete my copy from the server|the backup and', _sin(prive), re.I), 'privacy.html habla del respaldo automatico y la beta lo tiene apagado (P139)')
chk(not re.search(r'privacy:"[^"]*stay on this phone', idx), '`privacy` en ingles todavia dice «stay on this phone»')
# 4. El calendario por suscripcion no lleva montos: en modo sub, DESCRIPTION usa cal_desc
chk("icsEsc(sub?t('cal_desc'):t('rem_desc',{amount:amt}))" in idx, 'cambio lo que el calendario sube (posibles montos)')
m = re.search(r'cal_desc:"([^"]*)"', idx)
chk(m and not re.search(r'[₡$]|\{amount', m.group(1)), 'cal_desc lleva montos')
# 5. La encuesta solo sale por WhatsApp (o copiar); sin fetch ni otros dominios
chk(not re.search(r'fetch\(|XMLHttpRequest|sendBeacon', enc), 'la encuesta manda datos por red')
eurls = set(re.findall(r'https?://([a-zA-Z0-9.-]+)', enc)) - {'www.w3.org'}
chk(eurls <= {'wa.me'}, f'la encuesta usa otros dominios: {eurls}')
# 6. Direcciones armadas por pedazos ('https:'+'//...') o imagenes/scripts creados con src externo
idx6 = re.sub(r"\?\s*'https:'\s*:\s*location\.protocol", '', idx)   # 6v8.50 (729d491a): compara el protocolo, no arma una URL
chk(not re.search(r'["\'`]https?:["\'`]|["\'`]//[a-z0-9]', idx6), 'URL armada por pedazos (posible salida de red escondida)')
otros = re.findall(r"new Image\(\);[^;]*?\.src=([^;]{0,20})", idx) + re.findall(r'createElement\(["\']script["\']\)', idx)
chk(all(o.startswith("'stk/") for o in otros), f'la app crea imagenes o scripts con origen nuevo: {otros}')
# 7. «Borrar todo» borra el calendario del servidor
chk('if(CAL)calDelete();' in idx, '«Borrar todo» ya no borra el calendario del servidor')
# 8. El titulo de los eventos del calendario no lleva montos: en remindersICS no hay money( fuera de la DESCRIPTION sin suscripcion
m = re.search(r'function remindersICS\(sub\)\{(.*?)\nfunction ', idx, re.S)
cuerpo = (m.group(1) if m else '').replace("icsEsc(sub?t('cal_desc'):t('rem_desc',{amount:amt}))", '')
chk(m is not None, 'no encontre remindersICS')
titulos = re.findall(r'title=(t\([^;]*?\))[,;]', cuerpo)
chk(sorted(set(titulos)) == ["t('rem_pay_title')", "t('rem_title',{name:d.name})"], f'el titulo del calendario cambio: {titulos}')
chk(all(x in ("'SUMMARY:'+icsEsc(title)",) for x in re.findall(r"'SUMMARY:'\+[^,]*", cuerpo)), 'el SUMMARY del calendario cambio')
# 9 y 10 (spec 6v8.11 g, S2): lo que el servidor del calendario guarda. Se lee de la misma copia: ../servidor/calendario.mjs y ../app/privacidad.html
_raiz = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), '..')
_cal, _pol = os.path.join(_raiz, 'servidor', 'calendario.mjs'), os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'privacidad.html')
cal = open(_cal, encoding='utf-8').read() if os.path.exists(_cal) else ''
pol = re.sub(r'<[^>]+>', '', open(_pol, encoding='utf-8').read()) if os.path.exists(_pol) else ''
chk(cal and pol, 'no encontre servidor/calendario.mjs o app/privacidad.html junto a la app')
chk('Ko-fi' in pol, 'la política no nombra Ko-fi y la capa 82 sí enlaza a ese sitio')
# spec 6v8.52 f (Wil 21 nov 16:29:39Z): la página en inglés también dice donar, y las dos dicen que no guardamos esos datos
_pen = re.sub(r'<[^>]+>', '', prive)
chk('Ko-fi' in _pen, 'la política en inglés no nombra Ko-fi y la capa 82 sí enlaza a ese sitio')
chk('Homecoming no guarda ningún dato de quien dona' in pol and 'Homecoming does not keep any data about people who donate' in _pen, 'una de las dos políticas ya no dice que Homecoming no guarda los datos de quien dona')
# 9. Los días sin uso: si el servidor borra solo, la política dice el mismo número; si la política lo dice, el servidor lo hace
m = re.search(r'diasSinUso:\s*(\d+)', cal); n_srv = m.group(1) if m else None
m = re.search(r'(\d+) días sin que ningún calendario lo lea', pol); n_pol = m.group(1) if m else None   # la del calendario, no la del respaldo («…ningún teléfono la use»; Revisión, cierre de la tanda 4)
chk(n_srv == n_pol, f'días sin uso: el servidor dice {n_srv}, la política dice {n_pol}')
if n_srv: chk(re.search(r'tienda\.del\(k\)', cal) and 'r.data.u < limite' in cal, 'el servidor ya no borra los calendarios sin uso')
# 10. El IP: el servidor solo guarda su huella, la borra a más tardar al día siguiente, y la política lo dice
usa_ip = re.search(r'\bop\.ip\b|\bcontext\.ip\b|\bip\b', cal)
if usa_ip:
    usos = [l.strip() for l in cal.split('\n') if re.search(r'\bip\b', l) and not l.strip().startswith('//')]
    # el IP solo entra a la huella (SHA-256 o HMAC con sal) o pasa de una función a otra; nunca va a la tienda ni a una clave tal cual
    # (desde 8842212f la huella es crypto.subtle.sign('HMAC', llave, …ip…) con la sal del día)
    # se quitan de cada renglón los usos permitidos (y el comentario); si todavía queda «ip», es un uso fuera de la huella
    PERMITIDOS = [r"subtle\.sign\('HMAC', \w+, new TextEncoder\(\)\.encode\('ip:' \+ \(ip \|\| '[^']*'\)\)\)", r"\b(huella|hmac|HMAC|firma)\w*\([^()]*\)", r"^\s*(async\s+)?function \w+\([^)]*\)", r"\b\w+\(tienda, op\.ip, ahora\)"]
    def resto(u):
        u = re.sub(r"//.*$", '', u)
        for x in PERMITIDOS: u = re.sub(x, '', u)
        return u
    raros = [u for u in usos if re.search(r'\bip\b', resto(u))]
    chk(not raros, f'el servidor usa el IP fuera de la huella: {raros}')
    chk(not re.search(r"tienda\.set\([^;]*\bip\b", cal), 'el servidor guarda el IP en la tienda')
    chk("for (const k of await tienda.list('n/h/')) if (k.slice(4, 17) < hh) await tienda.del(k);" in cal and "schedule: '@daily'" in open(os.path.join(_raiz, 'netlify', 'functions', 'cal-limpiar.mjs'), encoding='utf-8').read(), 'las huellas del IP ya no se borran cada día')
chk(bool(usa_ip) == ('huella de tu IP' in pol), 'la política y el servidor no dicen lo mismo de la huella del IP')
# la limpieza corre una vez al día (medianoche UTC): una huella puede vivir hasta unas 48 h; la política dice «en menos de dos días»
if usa_ip: chk('La borra en menos de dos días' in pol, 'la política no dice cuánto vive la huella del IP («La borra en menos de dos días»)')
if fallas:
    print('FALLA:'); [print(' -', f) for f in fallas]; sys.exit(1)
print('OK: la politica coincide con el codigo (8 grupos; el 3 es el respaldo cifrado)')
